# Plataforma Inteligente de Recomendação de Cursos Online

Protótipo acadêmico para explorar recomendações de cursos com base no perfil e no histórico de aprendizagem. A API usa FastAPI e PyMongo assíncrono. O frontend Next.js ainda será implementado nas tarefas seguintes.

## Estrutura atual

- `backend/`: API FastAPI, conexão MongoDB, schemas Pydantic e repositórios.
- `frontend/`: reservado para a aplicação Next.js (T2.1).
- `docs/`: documentação do projeto e dos contratos de dados.
- `AGENTS.md` e `TASKS.md`: diretrizes e plano de implementação.

## Executar a API

É necessário ter Python instalado e disponível como `python`, além de uma instância MongoDB local ou uma URI de banco compatível. Na raiz do repositório, crie um ambiente virtual e instale as dependências:

```powershell
python -m venv backend/.venv
backend/.venv/Scripts/Activate.ps1
python -m pip install -r backend/requirements.txt
```

Copie `.env.example` para `.env` e ajuste `MONGODB_URL` e `MONGODB_DATABASE`. Gere e configure `JWT_SECRET_KEY` conforme `docs/auth-profile.md`; a API não inicia sem uma chave forte. Para MongoDB local, o padrão é `mongodb://localhost:27017`. Para um serviço remoto, use a URI fornecida por esse serviço e mantenha credenciais fora do repositório. A API carrega o `.env` na inicialização.

Inicie o servidor:

```powershell
python -m uvicorn app.main:app --reload --app-dir backend
```

A API fica em `http://localhost:8000`; a documentação interativa fica em `http://localhost:8000/docs` e o endpoint de saúde em `http://localhost:8000/health`. A API verifica a disponibilidade do banco ao iniciar, insere seis cursos fictícios identificados como demonstrativos sem sobrescrever dados existentes e encerra a conexão ao desligar. O catálogo está disponível em `/courses`; consulte os filtros em `docs/course-catalog.md`.

O ambiente inspecionado ainda não tem Python nem `mongod` acessíveis pelos comandos usuais, portanto a inicialização, autenticação e integração com banco não puderam ser executadas aqui.

## Frontend

O frontend ainda não foi inicializado; não há comando de execução disponível até a tarefa T2.1. Consulte `TASKS.md` para acompanhar a implementação.
