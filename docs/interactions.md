# Interações de aprendizagem

A API aceita os eventos `visualizacao`, `favorito`, `inicio` e `conclusao` em `POST /interactions`. A rota exige `Authorization: Bearer <token>` e recebe somente o curso e o tipo:

```json
{
  "curso_id": "660000000000000000000001",
  "tipo": "visualizacao"
}
```

O usuário é identificado pelo token, nunca por um campo do corpo. A API valida o ObjectId e confirma que o curso existe antes de gravar. Data/hora UTC e IDs são definidos no servidor. Uma requisição sem autenticação retorna 401; curso inexistente retorna 404; payload fora do contrato retorna 422. A resposta 201 não expõe o ID do usuário.
