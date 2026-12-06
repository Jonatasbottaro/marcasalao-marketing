# Revisão de identidade — campanha R4 (Fase E)

Campanha: `r4-agenda-por-profissional` · peça `r4-agenda-por-profissional-001` · tenant `marca-salao`
Execução: 05/12/2026, worktree `.workspace/worktrees/r4`, branch `feat/r4-primeira-campanha-piloto`.
Natureza: revisão **técnica** de identidade. Não é aprovação visual, editorial nem comercial.

## 1. Gate oficial executado

```
python .agents/skills/brand-visual-compliance/scripts/validate-brand.py \
  --tenant tenants/marca-salao \
  --request 02-reels-shorts/r4-agenda-por-profissional/pedido-r4-agenda-por-profissional.video-request.json \
  --composition .workspace/tmp/hf001/r4-agenda-por-profissional-001/instagram-reels-video/index.html --json
```

Saída (`fase-e-brand-gate-html.json`, exit 0): `ok: true`, `errors: []`, `technicalOnly: true`,
`humanReviewRequired: true`, `approvals: {visual:false, editorial:false, commercial:false}`.
A mesma invocação sem `--composition` também passou (`fase-e-brand-gate.json`).

Arquivos conferidos pelo gate: `frame.md`, `brand-kit.json`, `guardrails.json`, o VideoRequest e o
HTML gerado pelo caminho oficial.

## 2. O que foi conferido, item a item da Fase E

| Item | Fonte canônica | Estado na peça | Evidência |
| --- | --- | --- | --- |
| Logotipo oficial | Nenhum arquivo de marca define logo para **vídeo**. `brand-kit.monogram = "MS"`, `displayTitle = "MARCA SALAO"`. O PNG oficial (`marcas/marcasalao/comfyui/custom_nodes/servidor02_gemini/assets/marcasalao-logo.png`, SHA `574c50d4…`) é usado pela **arte de feed** (ComfyUI08) e como `logo` no manifesto editorial da v2.8. | **Não foi inventado logo nem usado logo paralelo.** A âncora de marca no vídeo é o `headerOverlay` tipográfico, exatamente como o contrato de vídeo prevê. O PNG oficial **não** entrou no quadro. | HTML gerado: `MARCA SALAO` + `AGENDAMENTO ONLINE` em header `#0E121C` de 170 px. |
| Cores | `frame.md` frontmatter `colors` + `brand-kit.palette` | Aplicadas sem nenhuma cor nova: `#121620`, `#F5C107`, `#F5F7FA`, `#B4C0D2`, `#0E121C`; status `#28B463`/`#8291AA`. | Diff programático frame ↔ brand-kit: **0 divergências** (7 cores + `headerBg` + 3 status). Cores presentes no HTML são exatamente essas 5 + `rgba(18,22,32,α)` do scrim. |
| Tipografia | `frame.md`/`brand-kit.typography` = Arial, bold em título e corpo | `font-family:Arial, sans-serif` em 12 declarações do HTML; manifesto usa `arialbd.ttf`/`arial.ttf` nas cenas. | grep do HTML gerado; `fontes/` da campanha. |
| Espaçamentos | `frame.md.spacing.headerHeight = 170` = `brand-kit.headerOverlay.height` | Header de 170 px; margens laterais 64 px; bloco de texto das cenas de demonstração ancorado a 269 px da base (`max(120, 1920×0,14)`). | CSS do HTML: `height:170px`, `left:64px; right:64px`, `bottom:269px`. |
| Componentes gráficos | `frame.md.components.headerOverlay` (label/badge/bg/text/`replaceLegacyLabel: "Meu Salão"`) | Header habilitado, label `MARCA SALAO`, badge `AGENDAMENTO ONLINE`, bg `#0E121C`, texto `#F5F7FA`. Nenhum componente do registry foi instalado ou usado. | `resolveVideoTokens` (`tenant.mjs:129-130`) + HTML. |
| Modelos anteriores | NS-001 v2.8 (VIDEO CLEAN vigente), v2.9.1 (artes), composições nativas `ns001-hf-v1`/`v11` | Mesma estrutura de manifesto `*.editorial.json`, mesmos `canvas` 1080×1920@30, mesmas `safeAreas`, mesmas fontes de captura (CAP-02 `52424a3d…`, CAP-03 `455505b4…`). Ver §3 para a divergência de paleta. | diff manifesto v2.8 × R4. |
| Regras do brand-kit | `defaultPreset`, `palette`, `typography`, `headerOverlay`, `uiLabels`, `tagline` | Todos os tokens consumidos pelo adaptador coincidem com o kit. `replaceLegacyLabel` respeitado: a palavra "Meu Salão" não aparece em nenhum texto da campanha. | `git status` vazio em `tenants/`. |
| Presets do Video Studio | `platform/src/tenant-policy-contract.ts:109` → `['saas-demo','shorts-completo']`; `brand-kit.defaultPreset = saas-demo` | O caminho desta peça é **VideoRequest → adaptador HyperFrames**, que não consome preset; a política do tenant valida o preset como `saas-demo`. O preset bitmap (`tools/preset_runner.py`) desenha o mesmo header de 170 px a partir do `brand-kit`, ou seja, as duas trilhas usam a mesma identidade. | leitura de código; nenhum arquivo de preset alterado. |

## 3. Continuidade com NS-001 — achado central (pendência de decisão do titular)

A NS-001 vigente tem **duas trilhas de identidade**, e a R4 precisa dizer em qual se encaixa:

| Trilha | Paleta real observada | Quem aplica |
| --- | --- | --- |
| Edição das artes de feed e das cenas claras (v2.8 → `render_local.py`) | petróleo `#025C5D` / menta `#EDFCF7` / texto `#1F2A33` | manifesto `campanha-v28.editorial.json` (bloco `brand` próprio + `logo` oficial com SHA) |
| Sistema de **vídeo** do tenant (`frame.md`, `kind: video`) e trilhas nativas HF v1/v1.1 com `identityException` | escura `#121620` / amarelo `#F5C107`; e, nas cenas nativas, o petróleo/menta preservado "da NS-001 aprovada (v2.9.1); frame.md global intocado" | `resolveVideoTokens` do adaptador; `provenance.json` de `ns001-hf-v11` |

`frame.md:226` veda **misturar** as duas paletas no mesmo quadro, e `frame.md:195-210` declara a arte
de feed como **sistema separado**. Logo: uma peça que use o chrome escuro do adaptador **não** pode
colocar dentro do quadro a arte menta da v2.9.1 nem a endcard no mesmo tratamento.

**Decisão autônoma tomada nesta R4** (registrada, não escondida): a campanha segue o **sistema de
vídeo canônico do tenant** — paleta escura do `frame.md` em todo o quadro, incluindo o fundo das
placas de mídia (`backgroundColor #121620`), para que placa, card de marca e scrim coincidam.
Consequência: a peça R4 **não é visualmente contínua** com as artes claras da NS-001 v2.8/v2.9.1,
embora use as **mesmas capturas reais**, o **mesmo canvas**, as **mesmas áreas seguras** e a
**mesma política VIDEO CLEAN**. As artes permanecem preservadas e nada foi reescrito.

Opções para o titular (nenhuma executada por esta sessão):

- **E-1 (status quo):** manter vídeo no sistema escuro do `frame.md`. Zero alteração de contrato;
  quebra de continuidade com a referência aprovada mais recente.
- **E-2:** render por composição **nativa** no modelo `ns001-hf-v11` (petróleo/menta com
  `identityException` declarada por pacote). Preserva a continuidade da NS-001, mas exige
  composição escrita à mão por campanha (é o oposto de "fluxo acessível sem alteração de código").
- **E-3:** atualizar `frame.md`/`brand-kit` para uma paleta única de vídeo e ajustar as peças
  futuras. **Não autorizado** nesta missão ("não alterar os arquivos oficiais de marca sem autorização").

## 4. Áreas seguras dos controles do Instagram (exigência da Fase E)

- As três áreas seguras da peça são **idênticas** às da v2.8 (`instagram-reels-video` 0,14/0,35/0,06/0,06;
  `facebook-reels-video` idem; `youtube-shorts` 0,12/0,25/0,06/0,08), com a mesma nota de serem
  **aproximações** a validar na interface real antes de publicar.
- `editorial_compose` aplicou o gate duro: **0 violações** nos três perfis; retângulo útil dos Reels
  = origem (64, 268) de 950×979 px.
- No HTML do render, o texto das cenas de demonstração termina a 269 px da base e o header ocupa os
  170 px do topo, compatíveis com a faixa superior reservada (0,14 × 1920 = 268 px) e com a inferior.
- Limitação: nada nesta fase confere pixel a pixel a sobreposição real dos controles do Instagram
  (ícones inferiores, nome de perfil). É revisão humana pendente, com snapshots.

## 5. Conformidade guardrails

- `forbiddenClaims` (whatsapp, sms, lembrete, 24h, automático, no-show, faltas, faturamento, agenda
  cheia, "meu salão"): **nenhuma ocorrência** no pedido, no manifesto, na narração ou no HTML.
- `forbiddenUiElements` (pagamento, cobrança, checkout, cartão): nenhuma ocorrência em texto. Na
  interface real o chip de status de pagamento aparece nos cartões da captura; foi tratado por
  recorte editorial (ver `fase-d-pecas.md`, item D-4) — **pendência de decisão do titular**.
- `audioPolicy`: `allowAudioTrack: false`, `requireExternalNarration: true`, `requireSrt: false`,
  `-an`. Confirmado: 0 faixas de áudio em todas as mídias; narração em TXT separado.

## 6. Arquivos oficiais de marca

`git status --porcelain -- tenants/ renderers/ platform/ tools/` → **vazio**.
`git diff --stat origin/main -- tenants/` → **vazio**.
Nenhum token, logo, preset ou guardrail foi alterado. As únicas novidades desta fase são arquivos
da própria campanha.

## 7. Pendências desta fase

1. **E-P1** — decidir a trilha de identidade do vídeo (E-1 × E-2 × E-3, §3).
2. **E-P2** — revisão visual humana com snapshots (contraste do amarelo `#F5C107` sobre `#121620`,
   legibilidade do texto grande nas placas e concorrência com a subline do adaptador).
3. **E-P3** — confirmar na interface real do Instagram/Facebook/Shorts as áreas seguras usadas.
4. **E-P4** — `hyperframes lint` não está ligado no wrapper do projeto (`tools/render_hyperframes.py`
   e `hf_adapter.mjs` só invocam `check`, com `--skip-check` como exceção do adaptador). Registro
   como lacuna do fluxo operacional para a tabela da Fase G; não foi contornado por linha de comando
   externa.

## 8. Gates complementares já executados no caminho oficial

Com `HF005_DIAG` apontando para `.workspace/logs/r4/fase-e-hf-diag.txt`, a mesma composição oficial
exit 0 registrou a sequência de marcadores:

```
COMPOSE_STARTED → COMPOSE_COMPLETED → CHECK_STARTED → CHECK_COMPLETED:0
```

Ou seja, **`hyperframes check` rodou e passou (exit 0)** dentro do caminho integrado, com a guarda de
rede ativa (o adaptador recusa executar check sem `NETWORK_GUARD_PRELOAD` e sem rede restrita —
`hf_adapter.mjs:276-283`). Nada foi desabilitado para obter esse verde. Node usado: `C:\Program
Files\nodejs\node` (v26.13.1), acima do mínimo `>=22` do adaptador.
