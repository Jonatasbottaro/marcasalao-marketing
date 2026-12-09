## Resumo

Correção mínima e cirúrgica do destino comercial da campanha **NS-001 — Organização e visibilidade da agenda**, sem reescrever o produto, sem renomear a marca, sem merge/deploy e sem tocar em Stripe/preços/planos/permissões.

Branch: `fix/ns-001-landing-conversao` · Base: `main` @ `91bb5e0` · Commit: `b143105`.

## Problemas encontrados, causa e alteração

### A. Identidade (NÃO resolvido — decisão do titular)
- **Problema:** domínio `marcasalao.com.br` exibe "Meu Salão"; marketing divulga "Marca Salão".
- **Causa:** strings de marca no código ("Meu Salão") divergem do domínio/`metadataBase` (`marcasalao.com.br`).
- **Estado:** **nenhuma renomeação aplicada.** Ver "Decisão pendente" abaixo.

### B. Claims sem comprovação (resolvido na home e /para-empresas)
- **Problema:** `5.000+ salões`, `100 mil agendamentos/mês`, `+40%`, `1.1★ App Store`, depoimentos de `faturamento +40%`/`faltas −60%`, `+40%/-70%/+25%`, "Resultados reais".
- **Causa:** métricas/depoimentos fabricados em `HeroSection`, `StatsSection`, `TestimonialsSection`, `CtaSection`, `para-empresas`.
- **Alteração:** removidas as seções de Stats e Depoimentos da home; substituídas por funções demonstráveis da agenda (dia/semana/mês, filtro por profissional/status, detalhes). `/para-empresas` sem números fabricados. **Nenhum depoimento fictício foi criado.**
- **Verificação de fonte:** `5.000/100 mil/+40%/1.1` não têm fonte no repositório; `4.9` só existe em mocks de teste. Confirmações/lembretes por WhatsApp existem em código (`src/lib/notifications/`), mas a promessa "reduza faltas / confirmação automática" foi removida das páginas públicas por não ter resultado comprovado.

### C. Jornada (resolvido)
- **Problema:** landing de marketplace/consumidor não corresponde ao CTA "conheça a agenda".
- **Alteração:** nova rota enxuta **`/conheca-a-agenda`** (server component; reusa Header/Footer e tokens da marca) com a mensagem da NS-001 e CTA neutro "Conheça a agenda" → `/register?role=gestor`. Home e `/para-empresas` passam a apontar CTAs de gestor coerentes.

### D. Atribuição / UTM (resolvido até o cadastro)
- **Problema:** UTMs chegam à landing mas se perdem rumo a `/register`.
- **Causa:** todos os CTAs usavam `href` literal (`/register`), sem propagar query.
- **Alteração:** `src/lib/utm.ts` (`withUtms`, allowlist `utm_*`, rejeita valor com caractere de controle/>200, **nunca gera URL absoluta → sem open redirect**) + `src/components/common/UtmLink.tsx` (Link next-intl que mescla UTMs atuais). Aplicado na home, `/para-empresas` e nova landing. Alvo relativo preservado; parâmetros pessoais/`gclid`/etc. descartados; compatível com links sem UTM.
- **Limitação:** `/register` não lê UTMs (só `role`); a atribuição sobrevive na URL até o cadastro, mas não é persistida em cookie/consentimento nem medida. Ver "Mensuração".

### E. Navegação / redes sociais (parcial)
- **Problema:** links sociais genéricos/placeholder.
- **Alteração:** removido `Instagram → https://instagram.com` (genérico) do Footer comum; mantido **WhatsApp oficial** (`wa.me/5531971428839`). Sem URL oficial confirmada de Instagram/YouTube, não foi inventado link. O `Footer` da landing (`src/components/landing/Footer.tsx`) tem ícones `#` — não alterado por ser componente da home; sinalizado.

## Evidência antes/depois (navegador)
- **Antes (produção):** home exibe "Meu Salão" + claims `5.000/100 mil/1.1/App Store/+40%/60%/depoimentos`; CTAs `/register` **sem UTM**.
- **Depois (local, dev server Next 15.5.28):**
  - `/conheca-a-agenda?utm_source=instagram&utm_medium=reel&utm_campaign=ns001` → CTAs `/register?role=gestor&utm_source=instagram&utm_medium=reel&utm_campaign=ns001` (UTM preservado); sem UTM → `/register?role=gestor`.
  - `/register?role=gestor&utm_...` carrega o formulário, pré-seleciona gestor (etapa 2 "Complete seu cadastro"), sem erro.
  - Home com UTM: claims fabricados = **nenhum**; Stats/Depoimentos ausentes; CTA preserva UTM.
  - `/para-empresas`: `+40%/-70%/+25%` removidos; CTA preserva UTM.
- **Limitação visual:** screenshots e viewport móvel não capturados (janela do in-app Browser invisível, viewport 0x0). Evidência estrutural por snapshot + evaluate_script. **Revisão visual desktop/móvel pendente.**

## Testes realizados
- `npx tsc -p tsconfig.check.json --noEmit` → exit 0.
- `npx next lint --dir src --max-warnings 0` → "No ESLint warnings or errors".
- `npx vitest run src/lib/utm.test.ts` → 5/5, 100% cobertura de `utm.ts`.
- Fluxo CTA→cadastro exercido em navegador (form carrega, role pré-selecionado).

## Estado dos itens
- **Claims:** fabricados removidos da proposta pública (home + /para-empresas); restou "30 dias de teste" como benefício (não resultado) — mantido e sinalizado.
- **Identidade:** NÃO alterada; "Meu Salão" permanece (decisão do titular).
- **Jornada:** landing dedicada + CTA de gestor coerentes.
- **UTMs:** preservados até `/register` (allowlist, seguro); persistência/mensura pendentes.
- **Móvel:** não exercitado (limitação de janela).

## Decisão pendente do titular
1. **Nome comercial:** Cenário A (Marca Salão = marca pública; Meu Salão = histórico a substituir) ou Cenário B (Marca Salão = divulgação; Meu Salão = produto). **Recomendação:** Cenário A — o domínio canônico, `metadataBase`, `robots/sitemap`, e-mails (`@marcasalao.com.br`) e o marketing já usam Marca Salão; "Meu Salão" é o nome histórico no código. Aplicar a troca global é mudança separada e maior.
2. **Destino final do CTA:** confirmar `/register?role=gestor` como destino aprovado (vs. fluxo de demonstração, que não existe hoje).
3. **Claims remanescentes** (ex.: "30 dias de teste", "Integração WhatsApp" em `/planos`): confirmar veracidade/autorização comercial.
4. **Redes sociais:** fornecer URLs oficiais de Instagram/YouTube para substituir placeholders.

## Mensuração (limitação)
Não há evento de conversão/analytics configurado; UTMs não são persistidos além da URL. Menor ajuste futuro: persistir UTMs (cookie de consentimento) e emitir evento de "cadastro concluído" — **não implementado aqui** (fora do escopo mínimo e exige política de consentimento).

## Test plan (homologação antes de deploy)
- [ ] Revisão visual desktop + móvel de `/`, `/conheca-a-agenda`, `/para-empresas`, `/register`.
- [ ] Decidir nome comercial (Cenário A/B) e destino do CTA.
- [ ] Validar remoção de claims é aceita comercialmente.
- [ ] Confirmar WhatsApp oficial e remover/realocar placeholders de redes.
- [ ] Definir se "30 dias de teste"/planos permanecem.
- [ ] Homologar preservação de UTM no fluxo real (com e sem parâmetros).
- [ ] Aprovar e só então merge/deploy (fora deste PR).