# AGENTS.md — Diretrizes para agentes de desenvolvimento

## 1. Visão geral do projeto

Este repositório contém uma **Plataforma Inteligente de Recomendação de Cursos Online**. O objetivo é entregar um protótipo funcional que analise o perfil, os interesses e o histórico de aprendizagem de cada usuário para recomendar cursos relevantes.

O sistema deve demonstrar, de ponta a ponta:

1. Cadastro e autenticação de usuários.
2. Catálogo pesquisável de cursos.
3. Coleta de interesses e objetivos de aprendizagem.
4. Registro de interações do usuário com cursos.
5. Geração de recomendações personalizadas.
6. Explicação simples dos motivos de cada recomendação.

O produto é um protótipo acadêmico. Priorize uma implementação funcional, compreensível, testável e demonstrável, evitando complexidade desnecessária.

## 2. Fonte de verdade e decisões de arquitetura

Em caso de conflito, siga esta ordem:

1. Requisitos explícitos do usuário na conversa atual.
2. Decisões arquiteturais registradas neste arquivo.
3. Tarefas e critérios de aceite de `TASKS.md`.
4. Proposta acadêmica original, quando não contrariar decisões mais recentes.

### Stack adotada

A proposta acadêmica original cita Node.js/Express, MongoDB, Python/Scikit-Learn e Bootstrap. Nas decisões mais recentes de implementação, a arquitetura foi modernizada para:

- **Frontend:** Next.js com React e TypeScript.
- **Estilização:** Tailwind CSS.
- **Backend/API:** Python com FastAPI e Pydantic.
- **Banco de dados:** MongoDB.
- **Machine Learning:** Python com Scikit-Learn.
- **Testes:** ferramentas nativas do ecossistema, como pytest para backend e testes adequados ao frontend.

Não introduza Node.js/Express como um segundo backend. Não reintroduza Bootstrap sem solicitação explícita. O Next.js usa Node.js apenas para executar o frontend quando necessário; a API de negócio permanece no FastAPI.

### Princípios arquiteturais

- Mantenha frontend, API e lógica de recomendação separados.
- A API FastAPI é a interface oficial entre o frontend e os serviços de backend.
- A lógica de negócio não deve ficar dentro dos componentes React.
- O acesso ao MongoDB deve ser centralizado em uma camada de persistência.
- O modelo de recomendação deve ser encapsulado em um módulo/serviço independente.
- Não acople a aplicação a um único algoritmo de recomendação.
- Use contratos e schemas explícitos para entrada e saída de dados.
- Comece com um modelo simples e justificável; evolua somente quando houver dados e evidências.

## 3. Comportamento esperado dos agentes de IA

Atue como um engenheiro de software sênior. Antes de alterar o projeto:

1. Leia este arquivo e `TASKS.md`.
2. Inspecione a estrutura existente e os arquivos relevantes.
3. Identifique o objetivo da tarefa e seus critérios de aceite.
4. Verifique se a implementação existente já resolve parte do problema.
5. Apresente um plano curto quando a tarefa envolver múltiplos arquivos ou decisões arquiteturais.

Durante a implementação:

- Faça alterações pequenas, coesas e fáceis de revisar.
- Preserve padrões já estabelecidos no repositório.
- Não reescreva arquivos ou módulos sem necessidade.
- Não crie funcionalidades fora do escopo solicitado.
- Não invente requisitos, dados, endpoints ou integrações.
- Se um requisito estiver ambíguo e puder alterar significativamente a arquitetura, pergunte antes de decidir.
- Se puder avançar com segurança, registre a suposição adotada.
- Atualize `TASKS.md` quando concluir uma tarefa ou alterar seu escopo.

Ao finalizar:

1. Execute os testes e verificações pertinentes.
2. Corrija falhas introduzidas pela alteração.
3. Informe arquivos criados ou modificados.
4. Informe comandos executados e resultados reais.
5. Liste limitações, pendências e suposições.
6. Não declare testes como aprovados se não foram executados.

## 4. Organização sugerida do repositório

Adapte a estrutura ao estado real do projeto, sem mover arquivos existentes desnecessariamente.

```text
/
├── frontend/                 # Next.js, React, TypeScript e Tailwind
│   ├── src/
│   │   ├── app/
│   │   ├── components/
│   │   ├── features/
│   │   ├── lib/
│   │   └── types/
│   └── ...
├── backend/                  # FastAPI
│   ├── app/
│   │   ├── api/
│   │   ├── core/
│   │   ├── models/
│   │   ├── schemas/
│   │   ├── repositories/
│   │   ├── services/
│   │   └── main.py
│   ├── ml/                   # preparação de dados e recomendação
│   └── tests/
├── docs/
├── .env.example
├── AGENTS.md
└── TASKS.md
```

A estrutura é uma referência, não uma exigência de reorganização imediata.

## 5. Requisitos funcionais do protótipo

### Usuários e perfil

- Permitir cadastro e autenticação.
- Armazenar informações mínimas necessárias ao protótipo.
- Permitir que o usuário informe interesses, temas e objetivos de aprendizagem.
- Permitir atualizar o próprio perfil.

### Catálogo de cursos

Cada curso deve poder conter, no mínimo:

- identificador;
- título;
- descrição;
- categoria ou área;
- nível de dificuldade;
- conjunto de tags/competências;
- carga horária;
- idioma;
- URL ou referência externa, quando aplicável.

Use dados fictícios claramente identificados ou dados de fontes autorizadas. Não apresente cursos fictícios como ofertas reais.

### Interações e histórico

Registre eventos úteis para personalização, por exemplo:

- visualização de curso;
- busca realizada;
- curso salvo/favoritado;
- curso iniciado;
- curso concluído;
- avaliação ou feedback, se implementado.

Colete somente o necessário para a finalidade acadêmica do protótipo.

### Recomendação

- Gerar uma lista ordenada de cursos relevantes para o usuário.
- Considerar os interesses e os objetivos do perfil.
- Considerar interações e histórico quando houver dados suficientes.
- Exibir uma justificativa compreensível para cada recomendação.
- Prever comportamento alternativo quando não houver histórico suficiente.
- Não afirmar que o sistema prevê tendências de mercado se essa fonte de dados não estiver implementada.

## 6. Diretrizes de Machine Learning

- Comece com uma abordagem baseline explicável, como similaridade de conteúdo usando tags, categorias e descrições.
- Scikit-Learn pode ser usado para vetorização e cálculo de similaridade, por exemplo TF-IDF e similaridade do cosseno.
- Não treine um modelo complexo sem conjunto de dados suficiente e critérios de avaliação.
- Separe preparação dos dados, treinamento, inferência e avaliação.
- Versione ou documente os artefatos do modelo; não dependa de caminhos locais pessoais.
- Trate ausência de dados, perfis novos e cursos sem metadados.
- Não use dados pessoais sensíveis como atributos de recomendação.
- Documente as limitações do algoritmo e a natureza experimental dos resultados.

## 7. API e contratos

- Use Pydantic para validar entradas e estruturar respostas.
- Mantenha endpoints REST consistentes e documentados.
- Utilize códigos HTTP apropriados e mensagens de erro úteis.
- Não exponha detalhes internos, credenciais ou stack traces ao cliente.
- Versione a API se isso se tornar necessário; não crie versionamento prematuramente.
- Configure CORS apenas para origens necessárias.
- Documente variáveis de ambiente em `.env.example`, sem valores secretos.

Endpoints iniciais esperados (os nomes podem ser ajustados de forma consistente):

- `GET /health`
- `POST /auth/register`
- `POST /auth/login`
- `GET /users/me`
- `PATCH /users/me`
- `GET /courses`
- `GET /courses/{course_id}`
- `POST /interactions`
- `GET /recommendations`

Não implemente todos de uma vez. Siga a ordem de `TASKS.md`.

## 8. Segurança, privacidade e qualidade

- Nunca coloque senhas, tokens, chaves ou strings privadas no código.
- Armazene senhas usando hash apropriado; nunca em texto puro.
- Valide e normalize dados recebidos do cliente.
- Proteja endpoints privados com autenticação.
- Evite retornar dados pessoais desnecessários.
- Trate erros de banco e falhas de serviços externos.
- Use logs sem registrar senhas, tokens ou dados pessoais desnecessários.
- Inclua `.env` no `.gitignore`.
- Forneça `.env.example` com nomes e valores demonstrativos.
- Escreva testes para regras de negócio, validações e endpoints importantes.

## 9. Frontend e experiência do usuário

- Construa uma interface responsiva e acessível.
- Utilize componentes reutilizáveis e tipagem explícita.
- Diferencie estados de carregamento, vazio, sucesso e erro.
- Não deixe botões sem ação funcional.
- Evite dados estáticos em telas que deveriam consumir a API, exceto em mocks claramente identificados.
- Exiba recomendações com título, categoria, nível e justificativa.
- Não prometa personalização baseada em histórico se o usuário ainda não gerou interações.

## 10. Dependências e decisões técnicas

- Antes de adicionar uma dependência, verifique se a funcionalidade já existe no projeto ou pode ser resolvida sem nova biblioteca.
- Prefira bibliotecas maduras, mantidas e compatíveis com a stack.
- Não atualize várias dependências simultaneamente sem necessidade.
- Registre decisões arquiteturais relevantes em `docs/` quando houver impacto duradouro.
- Não adicione serviços pagos ou APIs externas sem autorização explícita.

## 11. Definição de pronto

Uma tarefa só pode ser marcada como concluída quando:

- os critérios de aceite foram atendidos;
- a implementação está integrada ao fluxo existente;
- não há erros conhecidos introduzidos pela alteração;
- testes ou verificações adequadas foram executados;
- documentação/configuração necessária foi atualizada;
- limitações restantes foram registradas.

Se algum item não puder ser cumprido, marque a tarefa como bloqueada ou parcialmente concluída e explique o motivo.
