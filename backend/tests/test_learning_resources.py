import unittest

from app.data.demo_courses import DEMO_COURSES
from app.schemas.course import CourseCreate, LearningResource
from app.schemas.learning_path import LearningPathStep


class LearningResourceTests(unittest.TestCase):
    def test_demo_courses_have_valid_study_resources(self) -> None:
        for course in DEMO_COURSES:
            with self.subTest(course=course["titulo"]):
                validated = CourseCreate.model_validate(
                    {key: value for key, value in course.items() if key != "_id"}
                )
                self.assertGreaterEqual(len(validated.recursos), 1)

    def test_invalid_resource_url_is_rejected(self) -> None:
        with self.assertRaises(ValueError):
            LearningResource(titulo="Link inseguro", tipo="curso", url="javascript:alert(1)")

    def test_legacy_learning_path_step_defaults_to_no_resources(self) -> None:
        old_course = {key: value for key, value in DEMO_COURSES[0].items() if key != "recursos"}
        step = LearningPathStep.model_validate(
            {
                "ordem": 1,
                "curso": old_course,
                "objetivo": "Aprender fundamentos de Python",
                "justificativa": "Conteúdo inicial para aprender lógica com Python.",
            }
        )
        self.assertEqual(step.curso.recursos, [])


if __name__ == "__main__":
    unittest.main()
