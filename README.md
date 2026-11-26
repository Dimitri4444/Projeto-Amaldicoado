# Plataforma Inteligente de Recomendação de Cursos Online

Protótipo acadêmico para explorar recomendações de cursos com base no perfil e no histórico de aprendizagem. O frontend usa Next.js, React, TypeScript e Tailwind CSS; a API usa FastAPI e PyMongo assíncrono.

## Estrutura atual

- `backend/`: API FastAPI, conexão MongoDB, schemas Pydantic e repositórios.
- `frontend/`: aplicação Next.js em `frontend/src/app/`.
- `docs/`: documentação do projeto, contratos, catálogo e autenticação.
- `AGENTS.md` e `TASKS.md`: diretrizes e plano de implementação.

## Executar o backend

É necessário ter Python disponível como `python` e MongoDB local ou uma URI compatível. Na raiz, configure o ambiente:

```powershell
python -m venv backend/.venv
backend/.venv/Scripts/Activate.ps1
python -m pip install -r backend/requirements.txt
Copy-Item .env.example .env
```

Configure `JWT_SECRET_KEY` conforme `docs/auth-profile.md`, além de `MONGODB_URL` e `MONGODB_DATABASE`. Inicie a API:

```powershell
python -m uvicorn app.main:app --reload --app-dir backend
```

A API fica em `http://localhost:8000`; OpenAPI em `/docs` e saúde em `/health`. Interações autenticadas são registradas em `POST /interactions` e consultadas em `GET /interactions`; recomendações em `GET /recommendations`. Detalhes em `docs/interactions.md`, `docs/interaction-history.md` e `docs/recommendations.md`.

## Executar o frontend

É necessário Node.js 20.9 ou superior. Em outro terminal:

```powershell
cd frontend
npm install
Copy-Item .env.example .env.local
npm run dev
```

Acesse `http://localhost:3000`. A interface inclui catálogo, detalhes, cadastro, login, perfil e uma página de recomendações que informa a indisponibilidade até a Fase 4. Defina `NEXT_PUBLIC_API_URL` em `frontend/.env.local` quando a API usar outro endereço. Mais instruções em `frontend/README.md`.
