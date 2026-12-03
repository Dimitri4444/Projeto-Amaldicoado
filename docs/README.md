# Documentação

A visão de execução e a estrutura atual do protótipo estão descritas no `README.md` da raiz. As decisões arquiteturais e o plano de trabalho estão em `AGENTS.md` e `TASKS.md`.

## Configuração de ambiente

O backend carrega `.env` da pasta `backend/` e da raiz do projeto. `GEMINI_API_KEY` é a variável canônica; por compatibilidade, também aceita o nome antigo `GEMINY_API_KEY`. A chave é usada somente pela API FastAPI e nunca pelo frontend.

## Guias

- `course-catalog.md`: catálogo demonstrativo e filtros.
- `auth-profile.md`: autenticação e perfil.
- `interaction-history.md`: consulta do histórico.
- `recommendations.md`: ranking local, recomendações Gemini e limitações.
- `ai-learning-paths.md`: geração e consulta de trilhas com fallback.
