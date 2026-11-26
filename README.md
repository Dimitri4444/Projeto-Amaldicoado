# Plataforma Inteligente de Recomendação de Cursos Online

Protótipo acadêmico para explorar recomendações de cursos com base no perfil e no histórico de aprendizagem. A API existente usa FastAPI; o frontend Next.js e a persistência MongoDB ainda serão implementados nas tarefas seguintes.

## Estrutura atual

- `backend/`: API FastAPI existente.
- `frontend/`: reservado para a aplicação Next.js (T2.1).
- `docs/`: documentação do projeto.
- `AGENTS.md` e `TASKS.md`: diretrizes e plano de implementação.

## Executar a API atual

É necessário ter Python instalado e disponível como `python` no terminal. Na raiz do repositório, instale as dependências usadas pela aplicação e inicie o servidor:

```powershell
python -m pip install fastapi uvicorn
python -m uvicorn app.main:app --reload --app-dir backend
```

A API fica em `http://localhost:8000`; a documentação interativa fica em `http://localhost:8000/docs` e o endpoint de saúde em `http://localhost:8000/health`.

O ambiente inspecionado ainda não tem Python acessível pelo comando `python`, portanto esses comandos precisam ser executados após instalar/configurar Python. A API atual não lê o `.env.example` e ainda não usa MongoDB.

## Frontend e banco de dados

O frontend ainda não foi inicializado; não há comando de execução disponível até a tarefa T2.1. A conexão com MongoDB será tratada em T1.2. Consulte `TASKS.md` para acompanhar a implementação.
