# Operação Resultado 05 — NS-001 · Evidências de navegador

Data: 24/11/2026. Branch `fix/ns-001-landing-conversao` (clone auxiliar em `.workspace/clones/salao02`, `<RAIZ>` = `C:/Users/Usuario/Documents/GitHub/marcasalao-marketing`).
Servidor: `npm run dev` (Next 15.5.28) em `http://localhost:5000`. Navegador: Qoder in-app (browser-use). Sem cookies/consentimento de produção; localhost.

## 1. Antes (produção `https://marcasalao.com.br`)

- Home com `?utm_source=instagram&utm_medium=reel&utm_campaign=ns001`:
  - Marca exibida: **Meu Salão** (não Marca Salão).
  - Claims encontrados no corpo: `5.000`, `100 mil`, `1.1`, `App Store`, `+40%`, `60%`, `faturamento aumentou`, seção `Quem usa` (depoimentos).
  - CTAs: `Cadastrar` → `/register`; `Testar por 30 dias` → `/register`; `Cadastrar Salão` → `/register` — **todos sem UTM** (atribuição perdida já na saída da home).
- `/register` é etapa separada; a home não preserva UTMs na transição.

## 2. Depois (local, branch de correção)

### 2.1 Nova landing `/conheca-a-agenda`
- Com `?utm_source=instagram&utm_medium=reel&utm_campaign=ns001`:
  - H1: "Visualize os agendamentos do seu salão com mais clareza".
  - 2 CTAs "Conheça a agenda" → `/register?role=gestor&utm_source=instagram&utm_medium=reel&utm_campaign=ns001` (**UTM preservado**).
  - Nenhum claim quantitativo/depoimento fabricado.
- Sem UTM: CTAs → `/register?role=gestor` (limpo, sem duplicação).

### 2.2 Fluxo CTA → cadastro
- `/register?role=gestor&utm_source=...` carrega o formulário (`data-testid=register-form` presente), pré-seleciona gestor e avança para a etapa 2 ("Complete seu cadastro"), sem erro. UTMs permanecem na URL do /register (não lidas pelo formulário; persistidas só na URL — ver limitação no relatório).

### 2.3 Home `/` com `?utm_source=facebook&utm_medium=reel&utm_campaign=ns001`
- Claims fabricados encontrados: **nenhum** (`5.000`, `100 mil`, `1.1`, `App Store`, `+40%`, `60%`, `faturamento aumentou`, `Histórias de Sucesso`, `Quem usa` → ausentes).
- Seções de Stats e Depoimentos removidas (`hasStats=false`, `hasTestimonials=false`).
- CTA "Conheça a agenda" → `/register?role=gestor&utm_source=facebook&utm_medium=reel&utm_campaign=ns001` (UTM preservado).

### 2.4 `/para-empresas` com `?utm_source=instagram&utm_campaign=ns001`
- Claims fabricados (`+40%`, `-70%`, `+25%`, `Resultados reais`, `milhares de clientes`) → **removidos**.
- Restou `30 dias de teste` (benefício de recurso, não resultado) — mantido e sinalizado no relatório.
- CTAs "Começar agora" → `/register?role=gestor&utm_source=instagram&utm_campaign=ns001` (UTM preservado).

## 3. Verificações automatizadas
- `npx tsc -p tsconfig.check.json --noEmit` → exit 0.
- `npx next lint --dir src --max-warnings 0` → "No ESLint warnings or errors".
- `npx vitest run src/lib/utm.test.ts` → 5/5 OK, 100% cobertura de `src/lib/utm.ts`.

## 4. Limitações
- Screenshots não capturados: a janela do in-app Browser não estava visível (viewport 0x0); evidência estrutural via snapshot + evaluate_script. Para "antes/depois" visual, abrir a janela do Browser e recapturar.
- Viewport móvel não exercitado (mesma limitação de janela). Layout usa classes responsivas Tailwind; revisão visual móvel pendente.
- Teste usou servidor local; não houve cadastro real, cobrança ou serviço pago acionado.