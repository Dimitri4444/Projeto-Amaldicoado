# TASKS.md — Plano de implementação

## Projeto

**Plataforma Inteligente de Recomendação de Cursos Online**

## Objetivo

Construir um protótipo funcional de uma plataforma que utiliza perfil, interesses e histórico de aprendizagem para recomendar cursos online. O resultado deve permitir uma demonstração acadêmica clara do fluxo entre interface, API, banco de dados e mecanismo de recomendação.

## Stack definida

- Frontend: Next.js, React, TypeScript e Tailwind CSS.
- Backend: Python e FastAPI.
- Banco de dados: MongoDB.
- Recomendação: Python e Scikit-Learn.

> Nota de alinhamento: a proposta acadêmica original menciona Node.js/Express e Bootstrap. Para a implementação atual, este plano considera a arquitetura mais recente definida para Next.js + Tailwind e FastAPI. MongoDB e Scikit-Learn foram mantidos. Não desenvolver uma segunda API em Express.

## Como utilizar este plano

- Execute as fases na ordem indicada.
- Trabalhe em uma tarefa por vez ou em pequenos grupos com dependências claras.
- Antes de começar uma tarefa, confira `AGENTS.md` e o estado atual do repositório.
- Marque `[x]` somente depois de implementar e verificar.
- Se uma tarefa não puder ser concluída, registre o bloqueio e não simule sua conclusão.
- Não avance para funcionalidades sofisticadas de ML antes de existir um catálogo de cursos e dados de teste confiáveis.

---

## Fase 0 — Preparação e decisões

### T0.1 — Inspecionar o ambiente

- [x] Verificar a estrutura atual do repositório.
- [x] Identificar ferramentas, versões e dependências já instaladas.
- [x] Verificar se frontend, backend e banco já possuem configuração.
- [x] Identificar código existente que possa ser reutilizado.

**Diagnóstico:** o repositório contém `backend/app/main.py`, rotas de estudantes e questionário e seus modelos Pydantic. A API FastAPI já declara `/` e `/health`, configura CORS para `http://localhost:3000` e inclui essas rotas. Não foram encontrados diretórios ou manifestos de dependências do frontend, configuração de banco, `.gitignore` ou `.env.example`. Node.js 20.18.0 e npm 10.8.2 estão disponíveis. O comando `python` resolve para o alias da Microsoft Store, sem Python acessível; assim, a versão e as dependências Python não puderam ser verificadas. `mongod` também não foi encontrado no PATH. Nenhum arquivo existente foi substituído durante a inspeção.

**Aceite:** existe um diagnóstico curto do estado do projeto e nenhuma estrutura existente foi substituída sem justificativa.

### T0.2 — Definir estrutura inicial

- [x] Organizar ou confirmar as pastas `frontend/`, `backend/` e `docs/`.
- [x] Confirmar a localização de `AGENTS.md` e `TASKS.md`.
- [x] Criar `.gitignore`.
- [x] Criar `.env.example` sem segredos.
- [x] Documentar como iniciar cada parte do sistema e registrar o que ainda não pode ser iniciado.

**Execução documentada:** o `README.md` registra a instalação das dependências atuais e o comando para iniciar a API, além dos endereços de `/health` e `/docs`. `frontend/README.md` registra que o frontend ainda não existe e será inicializado em T2.1. `docs/README.md` esclarece que as variáveis de `.env.example` ainda não são consumidas. A conexão MongoDB permanece para T1.2.

**Aceite:** a estrutura é compreensível e existe uma orientação mínima para executar o projeto localmente. O frontend e o banco ainda não podem ser iniciados; essa limitação está documentada e vinculada às tarefas correspondentes.

---

## Fase 1 — Backend e persistência

### T1.1 — Inicializar a API FastAPI

- [x] Criar/confirmar a aplicação FastAPI.
- [x] Configurar carregamento de variáveis de ambiente via `.env` e ambiente do processo.
- [x] Criar/confirmar endpoint `GET /health`.
- [x] Configurar CORS para o frontend local, com origens configuráveis.
- [x] Separar configuração, rotas e inicialização.
- [x] Executar a API e verificar `/health` e `/docs` em ambiente com Python disponível.

**Implementação:** configuração em `backend/app/core/config.py`, rotas de status em `backend/app/routes/health.py` e inicialização em `backend/app/main.py`. Dependências e comandos estão documentados no `README.md` e em `backend/requirements.txt`.

**Verificação:** Python 3.15.2 e dependências instaladas em `backend/.venv`. API iniciada em `http://127.0.0.1:8000` com MongoDB local; `/health` e `/docs` responderam HTTP 200. O seeder foi ajustado para excluir `_id` antes da validação Pydantic.

### T1.2 — Conectar ao MongoDB

- [x] Definir a configuração de conexão por variáveis de ambiente.
- [x] Implementar conexão no ciclo de vida da API e encerramento adequado.
- [x] Criar camada de acesso a dados/repositórios reutilizável.
- [x] Tratar falhas com mensagens genéricas sem expor URI ou credenciais.
- [x] Documentar como configurar MongoDB local ou serviço compatível.
- [ ] Executar verificação de conexão e operação de leitura/escrita com MongoDB disponível.

**Implementação:** PyMongo assíncrono, `ping` durante a inicialização, fechamento no desligamento e repositório genérico em `backend/app/repositories/mongo_repository.py`. Erros MongoDB nas rotas retornam HTTP 503 com detalhe genérico. Configuração e instruções estão em `.env.example` e `README.md`.

**Aceite:** conexão e estrutura de persistência estão implementadas. A execução de uma operação de leitura/escrita ainda precisa ser verificada em ambiente com Python e MongoDB; ambos não estão acessíveis neste ambiente, então o aceite operacional permanece pendente.

### T1.3 — Definir modelos e schemas

- [x] Definir schema de usuário.
- [x] Definir schema de curso.
- [x] Definir schema de interação.
- [x] Definir schemas de entrada e saída com Pydantic.
- [x] Definir identificadores, datas e validações.
- [x] Evitar armazenar campos que não sejam necessários ao protótipo.
- [ ] Executar validações dos schemas em ambiente Python disponível.

**Implementação:** contratos de entrada, documento e resposta em `backend/app/schemas/`, com identificadores MongoDB validados, datas de interação normalizadas para UTC e resposta de usuário sem senha/hash. Os campos e regras estão descritos em `docs/schemas.md`. Rotas existentes ainda usam os modelos legados até as tarefas de integração.

**Aceite:** os contratos e validações estão definidos e documentados. A execução das validações permanece pendente porque Python não está acessível neste ambiente.

### T1.4 — Implementar catálogo de cursos

- [x] Implementar `GET /courses` com paginação básica.
- [x] Implementar filtros por categoria, nível e tags.
- [x] Implementar `GET /courses/{course_id}`.
- [x] Criar conjunto inicial de cursos de demonstração.
- [x] Identificar claramente os dados demonstrativos.
- [x] Verificar listagem, filtros e consulta por ID contra MongoDB local.

**Implementação:** rotas em `backend/app/routes/courses.py`, consultas paginadas em `backend/app/repositories/course_repository.py` e seis cursos fictícios inseridos de forma idempotente durante a inicialização. Todos são sinalizados com `demonstracao: true` e não têm URL de oferta. Parâmetros e comportamento estão em `docs/course-catalog.md`.

**Verificacao integrada:** `GET /courses?limit=20&offset=0` retornou 6 cursos; `GET /courses?categoria=Dados&tag=python` retornou 1; `GET /courses?tag=python` retornou 4. Corrigido HTTP 500 causado por incompatibilidade entre `CourseDocument` e `CourseResponse`.

**Aceite:** endpoints, filtros e carga inicial estão implementados e verificados contra MongoDB local.

### T1.5 — Implementar autenticação e perfil

**Correção:** novos cadastros persistem `criado_em`; perfis legados sem esse campo retornam `null` para evitar erro de validação em `/users/me`.

- [x] Implementar cadastro.
- [x] Implementar login.
- [x] Armazenar senhas com hash Argon2.
- [x] Implementar proteção de rotas privadas por bearer JWT.
- [x] Implementar `GET /users/me`.
- [x] Implementar `PATCH /users/me`.
- [x] Permitir registrar interesses e objetivos de aprendizagem.
- [ ] Verificar cadastro, login, autorização e atualização do perfil com MongoDB disponível.

**Implementação:** endpoints em `/auth/register`, `/auth/login`, `/users/me`; hash Argon2, JWT HS256 com expiração e chave configurada fora do código; índice único para e-mail; respostas de perfil omitem senha e hash. Configuração e fluxo estão em `docs/auth-profile.md`.

**Aceite:** fluxo e proteção estão implementados. A verificação integrada permanece pendente porque Python e MongoDB não estão acessíveis neste ambiente.

---

## Fase 2 — Frontend

### T2.1 — Inicializar Next.js

- [x] Criar aplicação Next.js com TypeScript e App Router.
- [x] Configurar Tailwind CSS.
- [x] Definir layout global e navegação acessível.
- [x] Configurar variável `NEXT_PUBLIC_API_URL` para a URL da API.
- [x] Criar componentes iniciais e indicador de estado de `/health`.
- [x] Executar typecheck, build e início local (resposta HTTP 200).
- [ ] Confirmar a chamada de `/health` com a API FastAPI em execução.

**Implementação:** aplicação em `frontend/`, página inicial responsiva, navegação, estilos Tailwind e cliente HTTP tipado para o endpoint de saúde. Instruções e configuração local em `frontend/README.md` e `frontend/.env.example`.

**Verificação:** `npm run typecheck` e `npm run build` passaram. O servidor de produção respondeu HTTP 200. A chamada efetiva de `/health` continua pendente, pois a API FastAPI não está em execução neste ambiente.

### T2.2 — Construir telas essenciais

- [x] Criar página inicial/apresentação.
- [x] Criar tela de cadastro e login.
- [x] Criar catálogo de cursos.
- [x] Criar página de detalhes do curso.
- [x] Criar tela de perfil e interesses.
- [x] Criar área de recomendações com indisponibilidade explicitada até a Fase 4.
- [x] Executar typecheck e build de produção.
- [ ] Percorrer os fluxos de formulário e estados com backend e MongoDB disponíveis.

**Implementação:** rotas `/`, `/login`, `/cadastro`, `/courses`, `/courses/[courseId]`, `/perfil` e `/recomendacoes`. Cadastro, login, catálogo, detalhes e perfil consomem os endpoints já disponíveis. Estados de carregamento, vazio, erro e perfil não autenticado estão cobertos. A tela de recomendações não simula resultados antes da implementação do serviço na Fase 4.

**Verificação:** typecheck e build de produção passaram. Os fluxos com dados reais continuam pendentes, pois o backend e MongoDB não estão disponíveis neste ambiente.

### T2.3 — Integrar frontend e backend

- [x] Centralizar chamadas HTTP e sessão bearer em `frontend/src/lib/api.ts`.
- [x] Integrar cadastro e login com a API.
- [x] Integrar catálogo, detalhes e filtros.
- [x] Integrar consulta e atualização do próprio perfil.
- [x] Tratar erros HTTP, validação e indisponibilidade da API com mensagens compreensíveis.
- [x] Manter regras de negócio no backend; o frontend apenas envia filtros e dados de perfil.
- [x] Executar typecheck e build de produção.
- [ ] Percorrer cadastro, login, catálogo e edição do perfil com API e MongoDB ativos.

**Implementação:** serviço HTTP centralizado, armazenamento de token por sessão do navegador, redirecionamento após cadastro/login, remoção do token em resposta 401 e apresentação de erros de conexão e validação. O contrato de recomendações segue indisponível até a Fase 4.

**Verificação:** `npm run typecheck` e `npm run build` passaram. O fluxo integrado permanece pendente sem Python, MongoDB e API em execução neste ambiente.

---

## Fase 3 — Dados de interação

### T3.1 — Registrar interações

- [x] Definir eventos suportados: visualização, favorito, início e conclusão.
- [x] Implementar `POST /interactions`.
- [x] Associar cada evento ao usuário autenticado e a um curso existente.
- [x] Registrar data/hora UTC e tipo de interação no servidor.
- [x] Validar autenticação, identificador e existência do curso.
- [ ] Verificar gravação com API e MongoDB disponíveis.

**Implementação:** a rota exige bearer JWT e aceita apenas `curso_id` e `tipo`, sem permitir que o cliente escolha o usuário ou a data. IDs inválidos são rejeitados pelo schema; curso inexistente retorna 404. O contrato está em `docs/interactions.md`.

**Aceite:** persistência e associação estão implementadas. A verificação operacional permanece pendente porque Python e MongoDB não estão acessíveis neste ambiente.

### T3.2 — Consultar histórico

- [x] Criar `GET /interactions` com paginação.
- [x] Ordenar eventos por data decrescente.
- [x] Restringir consulta ao usuário autenticado no token.
- [x] Exibir curso, tipo e data no frontend.
- [x] Cobrir estados de carregamento, vazio, erro e sessão ausente.
- [x] Executar typecheck e build de produção.
- [x] Verificar consulta do histórico com MongoDB local.

**Implementação:** agregação filtra pelo usuário antes de ordenar/paginar e associa título/categoria do curso. A rota não aceita user ID como parâmetro. A tela `/historico` é privada e mostra eventos do mais recente ao mais antigo, com carregamento incremental.

**Verificação integrada:** chamada autenticada a `GET /interactions?limit=20&offset=0` respondeu HTTP 200 com lista vazia (0 eventos) para usuário sem interações.

---

## Fase 4 — Sistema de recomendação

### T4.1 — Preparar dados para recomendação

- [x] Definir campos: título, descrição, categoria, nível e tags.
- [x] Normalizar texto do curso e do perfil.
- [x] Preparar interesses e objetivos como representação do usuário.
- [x] Usar catálogo demonstrativo e perfis de referência reproduzíveis.
- [x] Documentar limitações e hipóteses.

**Implementação:** preparadores em `backend/app/services/recommender.py`; cenários qualitativos e campos em `docs/recommendations.md`.

**Aceite:** entrada consistente e dados demonstrativos reproduzíveis estão definidos.

### T4.2 — Implementar baseline de conteúdo

- [x] Criar módulo independente de recomendação.
- [x] Utilizar TF-IDF para representar conteúdo.
- [x] Calcular similaridade cosseno entre perfil e cursos.
- [x] Ordenar por relevância com desempate determinístico.
- [x] Excluir cursos já concluídos.
- [x] Tratar perfil sem sinais comparáveis e catálogo vazio com fallback.
- [ ] Executar cenários no ambiente Python.

**Implementação:** baseline em `backend/app/services/recommender.py`; score em faixa relativa `0–1` e fallback sem score personalizado quando não há conteúdo comparável.

**Aceite:** comportamento está implementado e documentado; execução permanece pendente porque Python não está disponível neste ambiente.

### T4.3 — Incorporar interações do usuário

- [x] Definir pesos para favoritos, visualizações, inícios e conclusões.
- [x] Limitar a contribuição acumulada por curso.
- [x] Combinar perfil declarado e histórico em proporção documentada.
- [x] Excluir cursos concluídos da lista recomendada.
- [x] Documentar fórmula e limitações.
- [ ] Demonstrar mudança das recomendações com dados MongoDB.

**Regra:** visualização `0,2`, favorito `1,5`, início `1,0`, conclusão `0,5`; teto `2,0` por curso; combinação `75%` perfil e `25%` histórico quando ambas as fontes são úteis.

**Aceite:** regra implementada; demonstração integrada pendente sem ambiente Python/MongoDB.

### T4.4 — Integrar recomendador à API

- [x] Implementar `GET /recommendations` protegido por autenticação.
- [x] Recuperar perfil, histórico recente e catálogo.
- [x] Chamar serviço independente de recomendação.
- [x] Retornar curso, pontuação relativa e justificativa.
- [x] Tratar ausência de perfil/histórico e catálogo vazio.
- [x] Integrar a tela de recomendações ao endpoint.
- [x] Validar fluxo com backend e MongoDB ativos.

**Implementação:** rota em `backend/app/api/recommendations.py`; a tela `/recomendacoes` diferencia sugestões personalizadas de fallback e estados de carregamento, erro e ausência de sessão.

**Verificação integrada:** chamada autenticada a `GET /recommendations?limit=10` respondeu HTTP 200 com 6 cursos de fallback.

**Aceite:** integração implementada e validada com backend e MongoDB locais.

### T4.5 — Explicar recomendações

- [x] Basear justificativas em interesses, objetivos, tags e texto usados pelo algoritmo.
- [x] Evitar alegações sobre fatores que não entram no cálculo.
- [x] Exibir justificativa junto de cada curso recomendado.
- [x] Identificar score como similaridade relativa, sem promessa de qualidade.
- [x] Documentar explicações e limitações.

**Implementação:** `justificativa` é produzida pelo serviço e exibida na tela. Fallback é declarado como catálogo inicial, sem personalização nem pontuação.

**Aceite:** explicações acompanham os dados e operações efetivamente utilizados.

### T4.6 — Refinar recomendações com Gemini

- [x] Manter o ranking TF-IDF como baseline e limitar candidatos enviados ao provedor.
- [x] Solicitar reordenação e justificativas somente para cursos do catálogo.
- [x] Validar resposta estruturada e IDs; usar baseline se o provedor falhar.
- [x] Preservar segredos no backend e informar os dados enviados ao provedor.

**Implementação:** `POST /recommendations/generate` usa o SDK oficial `google-genai`; a tela permite acionar a geração e identifica a origem. Respostas inválidas ou indisponibilidade mantêm o fluxo via baseline.

### T4.7 — Gerar e salvar trilhas de aprendizagem

- [x] Gerar uma sequência progressiva limitada a cursos existentes.
- [x] Validar e persistir trilhas vinculadas ao usuário autenticado.
- [x] Disponibilizar criação, listagem e consulta de trilhas.
- [x] Integrar formulário e histórico de trilhas no frontend.
- [x] Documentar privacidade, fallback e limitações do provedor.

**Implementação:** endpoints em `backend/app/api/learning_paths.py`; serviço com validação de IDs e baseline local; interface em `/trilhas`.

**Verificação:** resposta estruturada do Gemini validada contra o catálogo real. O endpoint respondeu HTTP 201 e salvou uma trilha de fallback durante erros 500 intermitentes do provedor. Recomendações autenticadas responderam HTTP 200 com `origem: gemini` em uma execução integrada. Contas de teste foram removidas.

### T4.8 — Exibir materiais de estudo nas trilhas

- [x] Definir recursos tipados no contrato dos cursos e validar URLs HTTP(S).
- [x] Adicionar links verificados ao catálogo demonstrativo sem apresentá-los como ofertas dos cursos fictícios.
- [x] Migrar documentos demonstrativos existentes sem sobrescrever recursos já cadastrados.
- [x] Retornar recursos em cada etapa e manter compatibilidade com trilhas antigas.
- [x] Exibir links de cursos, vídeos e documentação em nova aba com atributos seguros.

**Implementação:** `CourseResponse` inclui `recursos`; o gerador de trilhas já serializa o curso completo. A tela `/trilhas` mostra os materiais do catálogo e um estado vazio quando não há links.

**Verificação integrada:** após reiniciar a API, `GET /courses` retornou 6 cursos com recursos cadastrados; `POST /learning-paths` retornou HTTP 201 com 2 etapas e 4 links. A conta temporária usada no fluxo foi removida.

### T4.9 — Exibir artigos relacionados aos cursos recomendados

- [x] Selecionar artigos e guias gratuitos de fontes oficiais para os cursos demonstrativos.
- [x] Exibir os links de artigos nos cartões correspondentes em `/recomendacoes`.
- [x] Incluir os artigos no catálogo de recursos e nas trilhas.
- [x] Atualizar documentos demonstrativos existentes sem duplicar links ou substituir recursos.
- [ ] Conferir visualmente os links com o backend e MongoDB locais ativos.

**Implementação:** cada curso demonstrativo recebeu um artigo/guia oficial relacionado. O seeder adiciona esses recursos idempotentemente aos documentos existentes. A tela de recomendações exibe os artigos sem dependência de API externa ou chave.

---

## Fase 5 — Testes e avaliação

### T5.1 — Testes de backend

- [ ] Testar schemas e validações.
- [ ] Testar endpoints principais.
- [ ] Testar autenticação e autorização.
- [ ] Testar persistência e consultas.
- [ ] Testar recomendador com cenários conhecidos.
- [ ] Testar ausência de perfil, histórico ou catálogo.

**Aceite:** os testes automatizados relevantes passam e os casos de borda importantes estão cobertos.

### T5.2 — Testes de frontend

- [ ] Verificar navegação e formulários.
- [ ] Verificar estados de carregamento, vazio e erro.
- [ ] Verificar responsividade.
- [ ] Verificar fluxo de autenticação.
- [ ] Verificar exibição das recomendações.

**Aceite:** os fluxos principais podem ser percorridos sem erros bloqueadores.

### T5.3 — Avaliar qualidade das recomendações

- [ ] Definir um pequeno conjunto de perfis de teste.
- [ ] Definir expectativas de cursos relevantes para cada perfil.
- [ ] Comparar resultados do recomendador com essas expectativas.
- [ ] Registrar exemplos de recomendações adequadas e inadequadas.
- [ ] Documentar limitações do conjunto de dados e do método.

**Aceite:** existe uma avaliação demonstrável e honesta; não afirmar precisão estatística sem metodologia e dados que a sustentem.

---

## Fase 6 — Finalização acadêmica e demonstração

### T6.1 — Preparar demonstração

- [ ] Criar dados demonstrativos consistentes.
- [ ] Preparar um usuário de demonstração sem credenciais reais.
- [ ] Preparar roteiro: cadastro/login, perfil, catálogo, interação e recomendação.
- [ ] Garantir que o sistema possa ser iniciado seguindo a documentação.

**Aceite:** outra pessoa consegue executar o protótipo e reproduzir o fluxo de demonstração.

### T6.2 — Documentar o projeto

- [ ] Documentar arquitetura e tecnologias.
- [ ] Documentar instalação e execução.
- [ ] Documentar variáveis de ambiente.
- [ ] Documentar endpoints principais.
- [ ] Explicar o algoritmo de recomendação.
- [ ] Registrar limitações, testes e resultados.

**Aceite:** a documentação corresponde ao que está realmente implementado.

### T6.3 — Revisão final

- [ ] Remover logs de depuração e código morto.
- [ ] Verificar ausência de segredos no repositório.
- [ ] Executar verificações finais.
- [ ] Revisar consistência entre implementação e objetivos acadêmicos.
- [ ] Atualizar o status de todas as tarefas.

**Aceite:** protótipo estável, documentado e pronto para apresentação.

---

## Fora do escopo inicial

Não implementar sem necessidade comprovada ou autorização:

- integração com plataformas comerciais de cursos;
- pagamentos ou assinaturas;
- chatbots ou tutores com LLM;
- recomendação baseada em tendências de mercado em tempo real;
- microsserviços e infraestrutura distribuída;
- treinamento de modelos complexos ou deep learning;
- implantação em produção com alta disponibilidade.

Esses itens podem ser considerados como evolução futura, mas não são necessários para comprovar o objetivo principal do protótipo.

## Critério global de conclusão

O projeto estará apto para demonstração quando um usuário puder:

1. Criar uma conta e entrar na plataforma.
2. Informar seus interesses e objetivos.
3. Explorar e consultar o catálogo de cursos.
4. Interagir com cursos para formar um histórico.
5. Receber recomendações ordenadas e justificadas.
6. Entender, pela documentação e pela demonstração, como os dados influenciam os resultados.
