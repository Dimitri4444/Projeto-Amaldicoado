# Recomendador de cursos

## Dados usados

Cada curso é representado por título, descrição, categoria, nível e tags. Interesses e objetivos declarados formam o texto do perfil. A normalização aplica `casefold`, normalização Unicode e remoção de diacríticos; o vetorizador também ignora acentos. Campos ausentes são tratados como texto vazio.

Os seis cursos fictícios semeados na coleção `courses` são os dados demonstrativos reprodutíveis. Perfis de referência para conferência manual:

- Interesses `python`, objetivo `construir APIs`: devem aproximar cursos de Python e FastAPI.
- Interesses `React`, `TypeScript`: deve aproximar Fundamentos de React e TypeScript.
- Interesses `MongoDB`: deve aproximar Fundamentos de MongoDB.
- Perfil e histórico vazios: catálogo em ordem alfabética, sem pontuação personalizada.

Esses exemplos descrevem expectativas qualitativas, não resultados de uma avaliação estatística.

## Baseline de conteúdo (T4.2)

`backend/app/services/recommender.py` ajusta `TfidfVectorizer` ao catálogo e aos textos do perfil/histórico, usando unigramas e bigramas. Calcula similaridade de cosseno entre o vetor do usuário e cada curso, ordena em ordem decrescente e desempata pelo título. Cursos com evento `conclusao` são excluídos. Catálogo vazio retorna lista vazia; perfil sem termos úteis ou sem correspondências retorna opções iniciais do catálogo sem pontuação personalizada.

## Interações (T4.3)

Pesos por evento: visualização `0,2`, favorito `1,5`, início `1,0`, conclusão `0,5`. A soma de eventos de um curso é limitada a `2,0`, reduzindo o peso de repetições. Quando há perfil declarado e histórico aproveitável, o vetor combinado usa `75%` do perfil e `25%` do histórico. Com apenas uma fonte útil, usa-se essa fonte. Cursos concluídos continuam excluídos, embora seus metadados possam informar interesses semelhantes.

## API e explicações (T4.4/T4.5)

`GET /recommendations?limit=10` requer autenticação. Responde com `personalizada`, `items`, curso, `pontuacao_relativa` e `justificativa`. A pontuação é similaridade cosseno entre `0` e `1`, relativa ao catálogo e ao perfil atuais; não é probabilidade, precisão ou garantia de qualidade.

As justificativas citam interesses/objetivos que aparecem nos metadados do curso, tags compartilhadas com cursos previamente marcados, ou a proximidade lexical entre título, descrição, categoria e tags. Quando não há sinal suficiente, a resposta informa que são sugestões iniciais do catálogo. O frontend mostra a justificativa junto de cada curso e não rotula fallback como personalização.

## Refinamento com Gemini

`POST /recommendations/generate?limit=10` pede ao Gemini para reordenar candidatos selecionados pelo TF-IDF. O modelo não pode introduzir cursos: cada ID e justificativa são validados contra o catálogo. A resposta contém `origem` (`gemini` ou `baseline`) e, em caso de fallback, um aviso. `GET /recommendations` permanece local e não aciona o provedor. Configuração, privacidade e limitações estão em `ai-learning-paths.md`.

## Limitações

O catálogo é pequeno e fictício, TF-IDF depende de sobreposição lexical e a pontuação muda quando catálogo/perfil mudam. Não há avaliação quantitativa, treinamento supervisionado, tendências de mercado nem inferência de qualidade. O cálculo é feito por requisição; não há artefato de modelo persistido.
