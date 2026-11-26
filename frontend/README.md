# Frontend — Trilhas

Aplicação Next.js com App Router, TypeScript e Tailwind CSS. Node.js 20.9 ou superior é necessário.

## Instalação e execução

```powershell
npm install
Copy-Item .env.example .env.local
npm run dev
```

Acesse `http://localhost:3000`. `NEXT_PUBLIC_API_URL` aponta para a API FastAPI e usa `http://localhost:8000` como padrão. As telas de catálogo, autenticação e perfil consomem os endpoints existentes. Recomendações permanecem indisponíveis até a Fase 4.

O token de autenticação é mantido em `sessionStorage` neste protótipo. Comandos disponíveis: `npm run dev`, `npm run build`, `npm run start` e `npm run typecheck`.