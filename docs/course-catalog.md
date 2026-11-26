# Cursos demonstrativos

O catálogo inicial contém seis cursos fictícios, incluídos automaticamente na coleção `courses` quando a API inicia. Todos retornam `demonstracao: true`, não têm URL de oferta e são inseridos por IDs estáveis apenas se ainda não existirem; a inicialização não sobrescreve cursos já cadastrados.

## API

- `GET /courses?limit=20&offset=0`: lista por título com total e paginação.
- `GET /courses?categoria=Dados&nivel=iniciante&tag=python`: aceita filtros combináveis; envie `tag` mais de uma vez para exigir todas as tags informadas.
- `GET /courses/{course_id}`: consulta por ObjectId MongoDB; IDs inválidos ou inexistentes retornam 404.
