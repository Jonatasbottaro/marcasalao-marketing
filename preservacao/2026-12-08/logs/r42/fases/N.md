# Fase N (sub-itens N.1–N.3) — T-063

Missão R4.2 — Presets Comerciais Reutilizáveis · §18 da missão
Executado em 2026-12-07 · sessão executora `62da5fb5-a261-4c85-9ec9-fce38b287c3c`
`planSessionId` (dono do plano, não identidade desta sessão): `3bcd1d6a-5b2b-4295-8d13-96604025ee63`
Plano: `e059b26c-9bc4-4c9c-a603-4fd2a91e2d0c` · item T-063 · attemptId `3155c214-1f70-4a12-85b0-348a914049bc`

## Raiz e áreas de trabalho

- `<RAIZ>` desta estação: `C:/Users/Usuario/Documents/GitHub/marcasalao-marketing`
- Trabalho técnico: `C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/worktrees/r42`
  (branch `feat/r42-presets-comerciais`, base `0520453` — ponta da Fase M)
- Evidências: `C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/logs/r42/{fases,runs}`
- Temporários da fase: `C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/tmp/r42-n`
- Nenhum arquivo do projeto foi escrito fora de `<RAIZ>`.

## O que foi provado

**Duas instâncias distintas do mesmo preset**, criadas somente pelas rotas oficiais
(`/api/projects/create` + `/api/presets/use`), ambas com `presetId
pc-saas-product-showcase` e `presetVersion 1.0.0`:

| instância | workId | mídia | validação da preset |
|---|---|---|---|
| R (referência) | `r42n-referencia` | 4 capturas versionadas do candidato C | `exitCode 0`, `valid: true` |
| C2 (área de clientes) | `r42n-clientes` | 5 PNGs sintéticos desta prova | `exitCode 0`, `valid: true` |

Mesma composição nativa nos dois:
`renderers/hyperframes/compositions/marca-salao/pc-saas-product-showcase`.

**N.3 — nada foi alterado para obter a segunda instância.** Só valores de campos e arquivos de
mídia/instância/narração dentro de `.workspace/`. Prova dupla: `git diff --name-only HEAD` vazio
para template, definição da preset, registro do catálogo, `tenants/`, `platform/src` e
`tools/studio`, e snapshot `sha256` de 19 arquivos de template + 1 entrada de registro + 3 vendor
idêntico antes e depois. `reuseUnchanged: true`, `gitClean: true`, nenhum `stage` residual.

Tabela N.1 com as **onze dimensões** medidas (estrutura, identidade, tipografia, layout,
destaques, movimento, timing, CTA, narração, especificações técnicas, procedência da mídia) está
em `docs/planejamento/R42-FASE-N.md` §2, com os valores numéricos do JSON do teste.

## Números medidos (não declarados)

- `valueCounts [21, 21]` · `mediaCounts [4, 5]` · `validateExitCodes [0, 0]`
- `templateFiles 19` · `registryEntries 1`
- `vendorHashes`: arimo-400 `c1f056f51c99a65a`, arimo-700 `181215e08de9ce41`, gsap `4408f4ab8934650f`
- movimento: candidato C 49 tweens / 37 asserções · preset 57 tweens / 63 asserções
- timing idêntico nos lados: camadas `25/4/6/5/6/4` s, fps `30`, canvas `1080x1920`
- exportação projetada pela Fila de Produção: `TENANT_ALLOWLIST` nos dois trabalhos
  (`manualCommandAllowed: false`) — bloqueio esperado por projeto, ver §A-05.

## Hashes de origem das mídias da instância R

```
d5bb996e8a85151f92d8d9f2cf4549b31018e961e64f04c302f86604cab14be8  filtros-agenda.png
b2bb5b6d61ec3e8b76640ea75d9ab6e4e5e620318a9a36951b339fd2da08b096  agenda-filtro-sem-header.png
8a48f9b68b4b8d46e95785db063411e645ea75afe54fd9587ae74a400d338613  busca-detalhe.png
17b44628b6f86b5ef1b475c3d4ddee6e7f97f22f212532e417f8c360360c7244  filtro-detalhe.png
```

O teste compara cada um contra o `sha256` declarado em
`renderers/hyperframes/compositions/marca-salao/r41-candidato-c/assets/provenance.json` e falha
se divergir.

## Gates desta estação

| gate | resultado | evidência |
|---|---|---|
| `tools/ci_studio_preset_reuse_proof.py --port 8808` | ok (11 dimensões, `reuseUnchanged: true`, `gitClean: true`) | `runs/2026-12-07T0612Z-T-063-N-reuse-proof.txt` |
| sonda de mídia (JPEG nomeado `.png` pela rota oficial) | `aceito: true`, `valid: true`, `ffd8ff`, 1080×1920 | `runs/2026-12-07T0616Z-T-063-N-sonda-midia.txt` |
| regressão K (`ci_studio_presets_proof.py`) | `studio-presets CI HTTP proof ok` | `runs/2026-12-07T0618Z-T-063-N-k-regressao.txt` |
| platform `npm test` | 1138 · 1131 pass · 0 fail · 7 skipped | `runs/2026-12-07T0618Z-T-063-N-npm-test.txt` |
| platform `npm run typecheck` + `content:presets` | rc 0; `not-allowlisted`, `internal-draft`, `[TEMPLATE_NOT_ALLOWLISTED]` | `runs/2026-12-07T0618Z-T-063-N-platform-checks.txt` |
| `python tools/run_tests.py --fast` | APROVADO · 555 · 0 falhas · 0 erros · 3 pulados · 36 módulos (dois passes: 359,6 s e 356,9 s) | `runs/2026-12-07T0618Z-T-063-N-fast.txt`, `runs/2026-12-07T0601Z-T-063-N-fast.txt` |
| verificação de procedência do `guardrails.json` | hipótese de config desatualizada **refutada** | `runs/2026-12-07T0601Z-T-063-N-verificacao-allowlist.txt` |

## Nota sobre os nomes de arquivo das evidências

Os nomes `…0612Z…`, `…0616Z…` e `…0618Z…` desta rodada adiantam o relógio UTC real: as
metas de arquivo nasceram entre **05:53Z e 05:59Z** (mtime), não nos minutos indicados. A
evidência é válida pelo conteúdo e pelo mtime; o desvio fica registrado aqui em vez de renomear
arquivos já referenciados no documento versionado. A partir desta nota, nomes novos usam UTC
verificado (`…0601Z…` para a verificação de allowlist).

## Alcance respeitado

Render: **nenhum** (a §18 não pede; render real é a Fase P). Áudio: nenhum gerado nem inserido —
narração segue TXT separado por trabalho (VIDEO CLEAN). Nenhuma alteração em allowlist, guardrails,
registro, catálogo, template, `tenants/`, `frontend/dist`, Salão02, HyperFrames ou nas PRs
#51/#58/#59. Nenhuma publicação, agendamento, deploy, API paga, instalação global ou sandbox
desativado. Nenhuma worktree ou branch de outra sessão tocada. Servidores criados por esta
sessão: os do próprio teste, encerrados pelo teste; nenhum processo alheio foi morto.

**Aprovação visual, editorial e comercial não são declaradas aqui** — pertencem ao titular.

## Pendências da Fase N

- **N.4** → T-064 "fluxo operacional pelo Studio" ( catálogo → usar preset → formulário →
  trabalhos → exportar → conferir arquivos), com o teste de navegador já receptivo ao caminho
  de retorno (Navegar ←) provado na Fase L.
- **N.5** → T-065 "testes negativos de campo" (dez cenários), incluindo o insumo novo **A-04**: hoje nenhuma camada
  recusa JPEG nomeado `.png`, então "arquivo inválido" precisa de asserção própria.
