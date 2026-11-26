# Schemas Pydantic

Os schemas em `backend/app/schemas/` separam contratos de entrada, documentos MongoDB e respostas públicas. Identificadores `_id` são validados como ObjectId de 24 caracteres hexadecimais e convertidos para string nos contratos. Datas de interação são normalizadas para UTC.

- Usuário: nome, e-mail, hash de senha, interesses e objetivos. `UserResponse` não inclui senha nem hash.
- Curso: título, descrição, categoria, nível, tags, carga horária, idioma, URL opcional e indicação de conteúdo demonstrativo.
- Interação: curso, tipo (visualização, favorito, início ou conclusão) e data UTC; o usuário deve ser associado pela API autenticada, não informado pelo cliente.

Os schemas novos definem os contratos para as próximas rotas. As rotas legadas de estudante e questionário serão migradas ao longo das tarefas de API.
