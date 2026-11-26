"""Baseline de recomendação por conteúdo com explicações reproduzíveis."""

from dataclasses import dataclass
import unicodedata
from typing import Any

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

INTERACTION_WEIGHTS = {
    "visualizacao": 0.2,
    "favorito": 1.5,
    "inicio": 1.0,
    "conclusao": 0.5,
}
MAX_WEIGHT_PER_COURSE = 2.0


@dataclass(frozen=True)
class RankedCourse:
    course: dict[str, Any]
    similarity: float | None
    explanation: str


def normalize_text(value: Any) -> str:
    text = unicodedata.normalize("NFKD", str(value or "").casefold())
    return "".join(character for character in text if not unicodedata.combining(character))


def course_document(course: dict[str, Any]) -> str:
    parts = [course.get("titulo", ""), course.get("descricao", ""), course.get("categoria", ""), course.get("nivel", "")]
    tags = course.get("tags") or []
    if isinstance(tags, (list, tuple, set)):
        parts.extend(tags)
    return normalize_text(" ".join(str(part) for part in parts if part))


def profile_document(profile: dict[str, Any]) -> str:
    parts = []
    for field in ("interesses", "objetivos_aprendizagem"):
        values = profile.get(field) or []
        if isinstance(values, (list, tuple, set)):
            parts.extend(str(value) for value in values if value)
    return normalize_text(" ".join(parts))


def _course_id(course: dict[str, Any]) -> str:
    return str(course.get("_id", course.get("id", "")))


def _fallback(courses: list[dict[str, Any]], limit: int, reason: str) -> list[RankedCourse]:
    ordered = sorted(courses, key=lambda course: normalize_text(course.get("titulo", "")))
    return [RankedCourse(course, None, reason) for course in ordered[:limit]]


def _explanation(
    course: dict[str, Any], profile: dict[str, Any], weighted_history: list[tuple[dict[str, Any], str, float]]
) -> str:
    candidate_text = course_document(course)
    for field, label in (("interesses", "interesse"), ("objetivos_aprendizagem", "objetivo")):
        for value in profile.get(field) or []:
            normalized = normalize_text(value)
            if normalized and normalized in candidate_text:
                return f"Relaciona-se ao seu {label} em {value.strip()}."

    candidate_tags = {normalize_text(tag) for tag in (course.get("tags") or [])}
    for previous, event_type, _ in weighted_history:
        shared = candidate_tags.intersection(normalize_text(tag) for tag in (previous.get("tags") or []))
        if shared:
            tag = sorted(shared)[0]
            event_label = {"favorito": "favoritou", "inicio": "iniciou", "visualizacao": "visualizou", "conclusao": "concluiu"}.get(event_type, "interagiu com")
            return f"Compartilha a tag {tag} com um curso que você {event_label}."

    return "Conteúdo próximo aos termos do seu perfil e do catálogo (título, descrição, categoria e tags)."


def recommend_courses(
    profile: dict[str, Any],
    courses: list[dict[str, Any]],
    interactions: list[dict[str, Any]],
    *,
    limit: int = 10,
) -> tuple[list[RankedCourse], bool]:
    if not courses or limit < 1:
        return [], False

    completed_ids = {str(event.get("curso_id")) for event in interactions if event.get("tipo") == "conclusao"}
    eligible = [course for course in courses if _course_id(course) not in completed_ids]
    has_declared_profile = bool(profile_document(profile))
    if not eligible:
        return [], has_declared_profile or bool(interactions)

    course_by_id = {_course_id(course): course for course in courses}
    grouped_history: dict[str, tuple[float, str, float]] = {}
    for event in interactions:
        event_type = str(event.get("tipo", ""))
        weight = INTERACTION_WEIGHTS.get(event_type, 0.0)
        course_id = str(event.get("curso_id", ""))
        if not weight or course_id not in course_by_id:
            continue
        old_total, old_type, old_strongest = grouped_history.get(course_id, (0.0, event_type, 0.0))
        strongest_type = event_type if weight > old_strongest else old_type
        grouped_history[course_id] = (min(old_total + weight, MAX_WEIGHT_PER_COURSE), strongest_type, max(weight, old_strongest))

    weighted_history = [
        (course_by_id[course_id], event_type, weight)
        for course_id, (weight, event_type, _) in grouped_history.items()
        if weight > 0
    ]
    course_texts = [course_document(course) for course in eligible]
    profile_text = profile_document(profile)
    corpus = [text for text in course_texts if text]
    if profile_text:
        corpus.append(profile_text)
    corpus.extend(course_document(course) for course, _, _ in weighted_history)
    if not corpus:
        return _fallback(eligible, limit, "Catálogo demonstrativo para explorar enquanto não há metadados suficientes."), False

    vectorizer = TfidfVectorizer(strip_accents="unicode", ngram_range=(1, 2), sublinear_tf=True)
    try:
        vectorizer.fit(corpus)
    except ValueError:
        return _fallback(eligible, limit, "Catálogo demonstrativo para explorar enquanto não há termos comparáveis."), False

    course_vectors = vectorizer.transform(course_texts)
    profile_vector = vectorizer.transform([profile_text]) if profile_text else None
    history_vector = None
    history_total = sum(weight for _, _, weight in weighted_history)
    if history_total:
        history_vector = sum(
            (vectorizer.transform([course_document(course)]) * weight for course, _, weight in weighted_history),
            start=vectorizer.transform([""]),
        ) / history_total

    if profile_vector is not None and profile_vector.nnz and history_vector is not None and history_vector.nnz:
        user_vector = profile_vector * 0.75 + history_vector * 0.25
    elif profile_vector is not None and profile_vector.nnz:
        user_vector = profile_vector
    elif history_vector is not None and history_vector.nnz:
        user_vector = history_vector
    else:
        return _fallback(eligible, limit, "Ainda não há termos comparáveis; sugestões iniciais do catálogo demonstrativo."), False

    scores = cosine_similarity(user_vector, course_vectors).ravel()
    if not len(scores) or max(scores) <= 0:
        return _fallback(eligible, limit, "Ainda não há correspondências textuais; sugestões iniciais do catálogo demonstrativo."), False

    ranked = sorted(zip(eligible, scores, strict=True), key=lambda pair: (-float(pair[1]), normalize_text(pair[0].get("titulo", ""))))
    return [
        RankedCourse(
            course=course,
            similarity=round(max(0.0, min(1.0, float(score))), 4),
            explanation=_explanation(course, profile, weighted_history),
        )
        for course, score in ranked[:limit]
    ], True
