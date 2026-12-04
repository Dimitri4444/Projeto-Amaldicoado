# Recomendações com IA e trilhas de aprendizagem

## Configuração

O backend aceita `GEMINI_API_KEY` como nome canônico e mantém compatibilidade com `GEMINY_API_KEY`. Configure também `GEMINI_MODEL` (padrão `gemini-3.5-flash-lite`) e, opcionalmente, `GEMINI_TIMEOUT_SECONDS` (padrão 25). Não use variáveis `NEXT_PUBLIC_*` para segredos.

O cliente usa o SDK Python oficial `google-genai` e a API de geração de conteúdo com resposta JSON estruturada validada por Pydantic. O modelo pode mudar via ambiente sem alteração de código.

## Recomendações com Gemini

`POST /recommendations/generate?limit=10` exige autenticação Bearer. A rota cria primeiro uma lista de candidatos com o recomendador TF-IDF e pede ao Gemini para reordenar e justificar somente esses cursos. O backend rejeita IDs ausentes, duplicados ou fora da lista.

`GET /recommendations?limit=10` continua fornecendo o ranking local sem chamada externa. Se o Gemini estiver sem configuração, indisponível ou retornar dados inválidos, o endpoint de geração responde com o ranking local, `origem: "baseline"` e um aviso. Respostas bem-sucedidas do provedor usam `origem: "gemini"`.

## Trilhas

- `POST /learning-paths` recebe `objetivo` e `limite_cursos` (1–8), gera uma sequência de cursos candidatos e salva o resultado para o usuário autenticado.
- `GET /learning-paths?limit=20&offset=0` lista as trilhas do próprio usuário.
- `GET /learning-paths/{id}` consulta uma trilha do próprio usuário; IDs inválidos ou de outra conta retornam 404.

Cada etapa inclui um curso existente no catálogo, ordem, objetivo de aprendizagem e justificativa. O backend valida a resposta do modelo e só persiste cursos que pertencem à lista de candidatos. Se não houver Gemini, falhar a chamada ou ocorrer validação inválida, cria uma trilha do ranking local. O campo `origem` identifica `gemini` ou `baseline`.

Cada `etapas[].curso` também inclui `recursos`: uma lista de links verificados cadastrados no catálogo, com título e tipo (`curso`, `video` ou `documentacao`). O Gemini não gera URLs. Cursos demonstrativos sem materiais associados retornam `recursos: []`; links cadastrados são materiais relacionados, não ofertas dos cursos fictícios.

## Dados enviados ao provedor

Para recomendar cursos, são enviados interesses, objetivos de aprendizagem e metadados resumidos dos cursos candidatos. Para gerar uma trilha, também é enviado o objetivo informado no formulário. Nome, e-mail, senha e histórico completo de interações não são enviados. O histórico pode influenciar a seleção local dos candidatos, sem ser incluído no prompt.

Os prompts não são persistidos pela aplicação; respostas de trilha e cursos selecionados são guardados no MongoDB associados ao usuário. Os dados enviados são processados pelo Google conforme os termos e configurações aplicáveis à conta e ao serviço Gemini; a aplicação não controla a retenção pelo provedor. A tela informa esse uso antes da geração.

## Limitações

O catálogo atual tem seis cursos demonstrativos, o que limita a variedade e a profundidade das trilhas. O Gemini organiza e explica apenas opções existentes; não valida cursos externos, pré-requisitos reais nem qualidade pedagógica. A qualidade gerada não é uma medida de precisão. Falhas do provedor mantêm o fluxo disponível pelo baseline local.
