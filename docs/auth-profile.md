# Autenticação e perfil

## Configuração

A API exige `JWT_SECRET_KEY` com pelo menos 32 bytes aleatórios e falha na inicialização se a chave estiver ausente ou curta. Gere uma chave local com:

```powershell
python -c "import secrets; print(secrets.token_urlsafe(32))"
```

Coloque o resultado em `.env` (não o compartilhe nem o versione). `ACCESS_TOKEN_EXPIRE_MINUTES` define a validade do token e usa 60 minutos por padrão.

## Endpoints

- `POST /auth/register`: recebe nome, e-mail, senha, interesses e objetivos; retorna o perfil público sem senha/hash.
- `POST /auth/login`: recebe e-mail e senha; retorna `access_token` bearer.
- `GET /users/me`: exige `Authorization: Bearer <token>` e retorna o perfil autenticado.
- `PATCH /users/me`: exige token e atualiza interesses e/ou objetivos. Envie uma lista vazia para limpar um campo.

Senhas são armazenadas com Argon2. Tokens JWT HS256 incluem sujeito, emissão e expiração; a chave permitida é fixa e a expiração é obrigatória. E-mails têm índice único no MongoDB. Credenciais inválidas retornam mensagens genéricas.
