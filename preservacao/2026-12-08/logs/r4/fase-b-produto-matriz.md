# R4 — Fase B: produto real e matriz de comprovação comercial

- Data: 05/12/2026 (verificações ao vivo em ~22:16 local / 01:12Z)
- Árvore de trabalho: `<RAIZ>/.workspace/worktrees/r4` @ `6568f5fea6ce06ee35d98abaf50d990f2cf5ce27`
- Método: três levantamentos independentes (docs de marca/contratos, mapa operacional Studio+HyperFrames, verdades do produto) + conferência direta desta sessão ao site em produção e ao repositório `Jonatasbottaro/Salao02`.
- Estados usados (exigidos pela missão): **comprovada utilizável / comprovada com ressalva / planejada não disponível / sem evidência / contraditória**.

## 1. O que o produto é, verificado

| Fato | Fonte | Observação |
| --- | --- | --- |
| `https://marcasalao.com.br` responde 200 | conferido nesta sessão | destino verificável para CTA |
| A aplicação servida no domínio exibe a marca **"Meu Salão"** (20× na home; 0× "Marca Salão") | home baixada nesta sessão + auditoria NS-001 | coerente com MKT-BRAND-001: "Meu Salão" é a identidade do produto/PWA, "Marca Salão" é a marca comercial. **Não é defeito a corrigir na peça.** |
| `/planos` responde 200 com Básico R$ 19,90/mês, Profissional R$ 89/mês, Premium "Consulte-nos" | conferido nesta sessão + `Salao02@main src/lib/pricing/plans.ts` | catálogo real, mas **uso em vídeo exige decisão comercial do titular** |
| `/register` responde 200 | auditoria NS-001 §3 (01/12) | autoatendimento existe; `/cadastro` e `/registro` são 404 (conferido nesta sessão) — não citar these |
| `/conheca-a-agenda` responde **404** | conferido nesta sessão + NS-001-PRONTIDAO B1 | a landing existe apenas na branch `fix/ns-001-landing-conversao`, PR #74 em **draft**, sem merge |
| `/rateios` 404 | conferido nesta sessão | rota da Multitrack Hub, não desta marca |
| Stripe Connect do salão **não concluído**; staging com Stripe test degradado | `Salao02@main docs/contexto/ESTADO-ATUAL.md` | não prometer recebimento/cobrança; UI de pagamento é vedada pelo `guardrails.json` |
| SMS/WhatsApp "opcionais degradados nos dois ambientes" | idem | alegações de notificação são proibidas pelo guardrail e sem suporte |
| Plano **Start** existe apenas como PRD na branch `codex/docs-plano-start` (1 commit, sem PR, sem merge); `plans.ts` da `main` tem `basico \| profissional \| premium` | `Salao02` via API | **não divulgar**; nem como "em breve" |

## 2. Matriz de comprovação

| # | Afirmação comercial | Evidência | Estado | Pode ser utilizada? |
| --- | --- | --- | --- | --- |
| 1 | Agenda dos atendimentos do salão em uma tela, com visões Dia/Semana/Mês e navegação por data ("Hoje") | `MATRIZ-VERACIDADE-COMERCIAL.md` A1–A3; `VALIDACAO-FUNCIONAL-AGENDA.md` §4/§8; `VALIDACAO-EXECUCAO-2026-11-05.md` §2; capturas versionadas `00-briefings/campanhas/NS-001/capturas/2026-11-05/01,04,05-*.png` | comprovada utilizável (histórica) | **Sim** — rever o produto na sessão de gravação antes do frame final |
| 2 | Filtro por profissional e por status; busca pelo nome do cliente | mesmas capturas `06,07,08-*.png`; A4–A6 | comprovada utilizável | **Sim** — busca por serviço/período **não existe** (A6: proibida) |
| 3 | Detalhes do atendimento: horário, cliente, profissional, serviço, preço, status | capturas `02,09-*.png`; A7 | comprovada utilizável | **Sim**, só com dados fictícios do fixture editorial |
| 4 | Confirmar manualmente um atendimento e o status ficar registrado | captura `03-*.png`; A8 (persistiu após recarga; nenhuma mensagem enviada) | comprovada utilizável | **Sim**, apenas como ato manual do gestor |
| 5 | Criar, remarcar ou excluir agendamento pela agenda do gestor | A13 — ausências verificadas no código | planejada não disponível | **Não** |
| 6 | Mostrar horários livres / slots vazios na agenda do gestor | A12; `guardrails.json` lista `exibicao-slots-disponiveis` como responsabilidade proibida em `/gestor/agenda` | sem evidência / vedada | **Não** |
| 7 | Gestão de profissionais da equipe | `Salao02@main docs/features.md` §"Equipe do salão" (`/api/team`); `01-insta-stories/03_profissionais.png` (02/10) | comprovada com ressalva | **Sim com ressalva** — entrega de notificação de convite não comprovada em produção |
| 8 | Cadastro de serviços | `features.md` (`/gestor/servicos`); `01-insta-stories/02_servicos.png`, `07_novo_servico.png` | comprovada com ressalva | **Sim com ressalva** — evidência de 02/10, sem revalidação atual |
| 9 | Regras de horário/disponibilidade e verificação de conflitos | `features.md` §"Agendamento" (slots, pausa, antecedência mínima, conflitos) | comprovada com ressalva | **Sim com ressalva** — nunca como "agenda cheia" |
| 10 | Gestão de clientes / CRM (histórico, notas, visitas) | `features.md` §"CRM e clientes"; `01-insta-stories/04_crm_clientes.png` | comprovada com ressalva | **Sim com ressalva** — captura histórica |
| 11 | Indicadores e relatórios (faturamento, ocupação, ticket médio) | `features.md` §"Analytics e relatórios"; `01-insta-stories/01_dashboard.png` | comprovada com ressalva | **Sim com ressalva** — proibido qualquer percentual de resultado (A18, M1) |
| 12 | Gestão de múltiplos salões / multi-unidade | multi-tenancy existe em código; "Multi-unidades" listado apenas no plano Premium | sem evidência de operação | **Não** |
| 13 | Pagamentos e comissões | `features.md` §"Pagamentos e Stripe" + ESTADO-ATUAL (Connect não concluído) | comprovada com ressalva forte | **Não** na peça (UI de cobrança é vedada por guardrail) |
| 14 | Acesso pelo celular / app instalável (PWA) | `Salao02@main src/app/manifest.ts` (`name: "Meu Salão"`, `display: standalone`); capturas mobile 390×844 | comprovada com ressalva | **Sim com ressalva** — jamais "testado em aparelho físico" (A11) |
| 15 | Cadastro de novos usuários sem contato humano | `/register` 200 em produção | comprovada utilizável | **Sim**, se o CTA apontar para destino funcional |
| 16 | Planos comerciais publicados com preços | `/planos` 200 + `plans.ts` | comprovada utilizável | **Só com decisão do titular** — preço em vídeo é compromisso que muda; a missão veda divulgar planos sem aprovação comercial |
| 17 | Plano Start (R$ 9,90) | só PRD em branch, ausente da `main` e do site | planejada não disponível | **Não** (explícito na missão §4.2) |
| 18 | 30 dias de teste | `plans.ts` e home; contra-evidência: pendência de "texto de trial incorreto após retorno sem pagamento" | comprovada com ressalva | **Sim com ressalva** — "30 dias de teste" é defensável; "sem cartão" não está comprovado |
| 19 | "5.000+ salões", "100 mil agendamentos/mês", "+40% de faturamento" | home do site, sem fonte; NS-001 M1 | sem evidência | **Não** |
| 20 | Nota "1,1★ App Store" / avaliação em loja | home; produto é PWA Next.js, sem trilha de app nativo | contraditória | **Não** |
| 21 | Lembretes/confirmações automáticas, WhatsApp, 24h, "automático" | A16: código existe, operação e autorização NÃO; termos já estão em `forbiddenClaims` | vedada | **Não** |
| 22 | Redução de faltas / no-show / faturamento garantido / agenda sempre cheia | nenhuma validação operacional; em `forbiddenClaims` | vedada | **Não** — e observar a contradição histórica do NS-001 v2.8 (§4 abaixo) |
| 23 | Marca comercial = Marca Salão; produto = Meu Salão; Studio Bella = fictício | `docs/decisoes/MKT-BRAND-001` (vigente) | comprovada utilizável | **Sim** — Studio Bella deve aparecer como demonstração, nunca como cliente real |

## 3. Consequências para a estratégia (Fase C)

1. Público: gestores/proprietários de salão (a agenda do gestor é a funcionalidade mais comprovada e é a única com capturas reais versionadas em 9:16-friendly 1440×900).
2. Dor→benefício defensável: "informação do dia espalhada" → "um só lugar para ver o dia, a semana e o mês" (A9/A10, formulação condicional, sem promessa de resultado).
3. CTA: raiz `https://marcasalao.com.br` (200 verificado). Proibidos `/conheca-a-agenda` (404) e `/gestor` (vedado pelo guia de destinos).
4. Sem preços, sem trial, sem Plano Start, sem números de tração, sem notificação automática.
5. Mídia factual: apenas capturas reais do produto (12 de 05/11 versionadas + 7 de 02/10) e artes de endcard já aprovadas; qualquer frame gerado precisa ser rotulado como demonstração.

## 4. Riscos e contradições registrados

- **`no-show`**: a narração aprovada do NS-001 v2.8 usa a palavra, que está em `guardrails.json:forbiddenClaims`. A R4 não repete o termo; a contradição é pendência de governança para o titular.
- **Paleta divergente**: `brand-kit.json` (amarelo/azul escuro) × artes publicadas no feed (verde-petróleo/menta), registrada sem resolução em `00-briefings/campanhas/NS-001/AUDITORIA-IDENTIDADE-VISUAL.md` §2. Para vídeo, vale o `frame.md` (paleta escura) — decisão de camada, não de gosto.
- **Nenhum MP4 versionado**: as peças NS-001 vivem em `.workspace/tmp/` da estação, ou seja, não existem em outra estação. A R4 precisa entregar a peça candidata em local versionado (ou declarar explicitamente que fica só em `.workspace/`).
- **D2 em aberto** (`docs/checklist-decisoes-titular.md`): ferramenta de analytics e ativação de UTMs não decididas. Enquanto aberta, a peça não pode prometer URL com UTMs; marcação `<!-- rastreamento: NÃO CONFIGURADO -->` obrigatória.
- **`nativeProjectSha256Allowlist`** tem 4 hashes fixados por teste; composição nativa nova exige incremento no mesmo PR (precedente 3→4, pino em `tools/tests/test_tenant_contracts.py:180`).

## 5. Fontes

`tenants/marca-salao/{brand-kit.json,guardrails.json,frame.md}`; `00-briefings/campanhas/NS-001/{MATRIZ-VERACIDADE-COMERCIAL,VALIDACAO-FUNCIONAL-AGENDA,VALIDACAO-EXECUCAO-2026-11-05,INVENTARIO-CAPTURAS-E-PLANO-GRAVACAO,AUDITORIA-IDENTIDADE-VISUAL,REGISTRO-APROVACAO-2026-11-24,ADAPTACAO-CANAIS-E-UTM}.md`; `docs/decisoes/MKT-BRAND-001`, `MKT-VIDEO-002`, `MKT-VIDEO-003`; `docs/auditorias/NS-001-PRONTIDAO-COMERCIAL.md`; `06-validacao-destinos/GUIA-VALIDACAO-DESTINOS-NS001-NS002.md`; `Jonatasbottaro/Salao02@main` (`docs/features.md`, `docs/contexto/ESTADO-ATUAL.md`, `src/lib/pricing/plans.ts`, `src/app/manifest.ts`); site ao vivo em 05/12 (HTML salvo em `<RAIZ>/.workspace/tmp/r4/web/`).
