# Cursos demonstrativos

O catálogo inicial contém seis cursos fictícios, incluídos automaticamente na coleção `courses` quando a API inicia. Todos retornam `demonstracao: true` e não têm URL de oferta. Cada curso inclui `recursos`, uma lista de materiais reais de estudo (cursos, vídeos ou documentação) com `titulo`, `tipo` e URL HTTP(S). Esses materiais relacionados não são ofertas dos cursos fictícios. Cursos são inseridos por IDs estáveis apenas se ainda não existirem; na inicialização, materiais são adicionados uma vez aos documentos demonstrativos antigos que não tinham o campo, sem substituir dados já existentes.

O endpoint de trilhas retorna os recursos junto a cada curso dentro de `etapas[].curso.recursos`. Trilhas antigas sem recursos continuam válidas e retornam uma lista vazia.

## API

- `GET /courses?limit=20&offset=0`: lista por título com total e paginação.
- `GET /courses?categoria=Dados&nivel=iniciante&tag=python`: aceita filtros combináveis; envie `tag` mais de uma vez para exigir todas as tags informadas.
- `GET /courses/{course_id}`: consulta por ObjectId MongoDB; IDs inválidos ou inexistentes retornam 404.
