# R4.2 Fase N — homologação da reutilização

> **Conferência AUD-01.1 (22/12/2026):** os artefatos N.1–N.3 citados (incluindo
> `tools/ci_studio_preset_reuse_proof.py`) estão presentes na `main` (os commits
> `af8fd7ce` e `e891f7be` são ancestrais de `origin/main`); N.4/N.5 não foram reverificados
> nesta auditoria. A branch `feat/r42-presets-comerciais` não foi integrada como um todo e as
> menções "sem PR, sem merge" valem para a data de escrita. Este documento é registro de
> fase, não estado vigente nem autorização. Aderência integral ao código atual e a decisão
> comercial sobre presets/allowlist seguem pendentes (P-09/P-10). Estado vigente:
> [ESTADO-ATUAL.md](../contexto/ESTADO-ATUAL.md); missões:
> [GESTAO-DE-MISSOES.md](../governanca/GESTAO-DE-MISSOES.md).

Registro da §18 da missão (`docs/planejamento/R42-MISSAO-presets-comerciais.md`, linhas
1343–1440: N.1 cenário de referência, N.2 segunda instância independente, N.3 restrições do
segundo cenário, N.4 teste operacional, N.5 testes negativos). Base: branch
`feat/r42-presets-comerciais`, worktree `.workspace/worktrees/r42`, HEAD inicial `0520453`
(ponta da Fase M). `<RAIZ>` é o `git rev-parse --show-toplevel` da estação; os caminhos abaixo
são relativos a ela. Estado deste documento: **N.1, N.2 e N.3 executados e provados por prova
HTTP versionada**; N.4 e N.5 seguem como itens próprios da fila (T-064 e T-065). Sem render,
sem PR, sem merge; a preset continua **bloqueada para exportação** porque o hash
`c1efc9a4…` não está na allowlist do tenant — decisão do titular, não contornada aqui.

## 0. Por que a fase foi decomposta

A §18 é a fase de aceite e pede quatro coisas de naturezas diferentes: duas instâncias e um
comparativo medido (N.1–N.3), um fluxo operacional em navegador real (N.4) e uma matriz de
recusas (N.5). O driver permite decompor com `taskflow_add` registrando a mudança na tabela de
re-semeadura no mesmo commit — é o que este commit faz:

| Filho | ID | Escopo | Depende de |
|---|---|---|---|
| N.1–N.3 | T-063 | duas instâncias do mesmo preset, tabela de onze dimensões, prova de que nada foi alterado | — (executado aqui) |
| N.4 | T-064 | fluxo operacional completo em navegador, com capturas e console | T-063 |
| N.5 | T-065 | matriz dos dez cenários negativos, incluindo os três hoje sem prova | T-063 |

T-054 (o pai) só fecha quando os três fecharem.

## 1. As duas instâncias (N.1 e N.2)

Ambas criadas **só pelas rotas oficiais** do Video Studio (`POST /api/projects/create`,
`POST /api/presets/use`, `GET /api/works/preset`, `POST /api/presets/validate`) pela prova
versionada `tools/ci_studio_preset_reuse_proof.py`. Nenhum arquivo de trabalho foi escrito à mão.

| | instância R | instância C2 |
|---|---|---|
| trabalho | `r42n-referencia` | `r42n-clientes` |
| preset | `pc-saas-product-showcase` | `pc-saas-product-showcase` |
| versão | `1.0.0` | `1.0.0` |
| projeto nativo | `renderers/hyperframes/compositions/marca-salao/pc-saas-product-showcase` | o mesmo, byte a byte |
| tema | agenda por profissional (equivalente ao candidato C da R4.1) | cadastro e gestão de clientes |
| valores | 21 campos enviados | 21 campos enviados, texto diferente nos cinco títulos e no CTA |
| mídia | 4 espaços com as capturas **versionadas do candidato C** | 5 espaços com PNGs sintéticos desta prova |
| narração | 5 cenas, 25 000 ms, TXT separado | 5 cenas, 25 000 ms, TXT separado |
| validação | `valid: true`, `exitCode: 0` | `valid: true`, `exitCode: 0` |
| exportação | bloqueada por `TENANT_ALLOWLIST`, rota `fila-de-producao`, `manualCommandAllowed: false` | idem |
| identidade no disco | `manifestSha256` próprio, `matches: true`, nenhum `preset-instance.next.json` sobrando | idem, digest diferente do R |

**N.2 escolhida por evidência.** "Cadastro e gestão de clientes" é funcionalidade real e
documentada: `docs/historico/2026-11-02-apresentacao-sistema-salao02.md:11` descreve tutorial de
cerca de 30 s sobre "cadastro, lista de clientes, ficha, histórico, preferências e agendamento";
`01-insta-stories/README.md` nomeia `04_crm_clientes.png - CRM Clientes`; o fixture do produto em
`docs/contexto/ESTADO-ATUAL.md:2507` carrega "10 clientes". Não é escolha por aparência.

**Por que a mídia da C2 é sintética.** As únicas imagens dessa área no repositório são arte de
story acabada: 1080×1920, bytes JPEG (`ffd8ff`) com extensão `.png` (medido em
`01-insta-stories/01_dashboard.png`, `04_crm_clientes.png` e `05_agenda.png`). Os espaços da
preset pedem captura de tela 16:9 com origem `screen-capture`; alimentar um espaço de "captura"
com arte de feed pronta seria declarar procedência falsa. A §18 N.2 prevê exatamente esse caso:
usar **cenário técnico sintético claramente identificado**, sem classificá-lo como campanha
comercial. Os valores enviados dizem isso no próprio texto
(`beneficio-info: "Cenario tecnico, nao campanha comercial"`).

## 2. Tabela N.1 — onze dimensões medidas

As dez dimensões listadas na §18 N.1, mais **procedência da mídia** (11ª), porque sem ela a
diferença entre R e C2 não fica auditável. Todos os números vêm da execução da prova
(`runs/2026-12-07T0612Z-T-063-N-reuse-proof.txt`, evidência local de estação); igualdades
afirmadas aqui são **asserções do script**, não descrição.

| # | Dimensão | Candidato C (R4.1) | Preset / instância R | Instância C2 | Diferença registrada |
|---|---|---|---|---|---|
| 1 | estrutura | 5 sub-composições, 6 HTML, 5 clips | 5 cenas declaradas, 6 HTML, 5 clips, ids `s1..s5` | mesmo template | nomes de arquivo mudam (`c1..c5` → `s1..s5`); número de cenas igual |
| 2 | identidade | 11 cores hex, família `Marca Salão Sans` | 9 cores hex, mesma família | idêntica à R | a paleta canônica do tenant (`#121620 #222C40 #F5C107 #4F8CFF #28B463`) está presente nos dois, asserido |
| 3 | tipografia | 2 `@font-face`; vendor `arimo-400 c1f056f5…`, `arimo-700 181215e0…`, `gsap 4408f4ab…` | os mesmos três hashes | mesmos arquivos da preset | os três arquivos vendor são **byte a byte idênticos** nos dois lados (asserção) |
| 4 | layout | 6 `<img>`, 5 clips, canvas 1080×1920 | 5 `<img>` ligados a 5 `data-var-src`, canvas 1080×1920 | layout idêntico, conteúdo trocado | o candidato C fixa imagens no HTML; a preset liga cada imagem a um espaço |
| 5 | destaques | 0 `data-var-text`, 0 `data-var-src` | 21 `data-var-text`, 5 `data-var-src`, 5 blocos de variáveis | 21 valores vindos do formulário | **diferença estrutural relevante**: só a preset é parametrizável |
| 6 | movimento | 6 chamadas GSAP, 49 ops de tween, 6 timelines, 37 asserções | 6 chamadas, 57 ops, 6 timelines, 63 asserções | mesmo movimento (arquivo não mudou) | a preset adiciona o anel de destaque e variáveis animadas |
| 7 | timing | camadas 25/4/6/5/6/4 s, 30 fps | idêntico (asserção) | 25 000 ms nos dois painéis | duração preservada: 4/6/5/6/4 somando 25 s |
| 8 | CTA | cena 5 tem `Conheça o` + `Marca Salão` + `marcasalao.com.br` | cena 5 tem `Conheça o` + pill `Conheça o sistema` (default) + domínio | `cta-encerramento` = "Veja o cadastro no site" (R usou "Conheca o Marca Salao") | duas CTAs diferentes sem tocar HTML; ver achado A-01 |
| 9 | narração | `narracao.txt` versionado, texto separado | 5 cenas, 25 000 ms, TXT gravado por trabalho | 5 cenas, 25 000 ms, TXT gravado por trabalho | nenhum áudio gerado em nenhuma das três |
| 10 | especificações técnicas | reel vertical 1080×1920, 30 fps, 25 s, VIDEO CLEAN (manifesto R4.1) | 3 perfis resolvidos (`instagram-reels-video`, `facebook-reels-video`, `youtube-shorts`), `mediaKind: video` | idem | catálogo: 9:16 1080×1920 nos três perfis; exportação projetada pela Fila e bloqueada |
| 11 | procedência da mídia | recortes de `CAP-03-v24-filtro.jpg` | 4 espaços com as capturas do candidato C, hashes batendo com `assets/provenance.json` | 5 espaços com PNGs sintéticos gerados pelo ffmpeg portátil da prova | R reusa mídia real do C; C2 é claramente técnica |

Hashes de origem conferidos na prova (`d5bb996e…`, `b2bb5b6d…`, `8a48f9b6…`, `17b44628…`) são os
mesmos declarados em `renderers/hyperframes/compositions/marca-salao/r41-candidato-c/assets/provenance.json`.

Não houve comparação de MP4: a fase não renderiza. A missão autoriza expressamente não exigir
igualdade byte a byte do arquivo final, e o que se podia medir sem pixel — estrutura, timing,
identidade, tipografia, movimento, variáveis — foi medido nos arquivos.

## 3. N.3 — o que não foi preciso alterar

A prova congela o estado antes e refaz a conferência depois:

- **template** (`renderers/hyperframes/compositions/marca-salao/pc-saas-product-showcase`):
  19 arquivos, mesmo SHA-256 em cada um;
- **definição** (`presets/pc-saas-product-showcase/1.0.0.json`): mesmo SHA-256;
- **registro** (`platform/registry/preset-templates.json`): mesmo SHA-256, 1 entrada,
  `contentSha256 = c1efc9a4e426…`;
- **allowlist** (`tenants/marca-salao/guardrails.json`): mesmo SHA-256 e o hash canônico continua
  **ausente** — as duas instâncias seguem com exportação bloqueada;
- **nenhum template novo**: `presets/` segue com uma pasta e a lista de composições do tenant não
  ganhou entrada;
- **nenhuma cópia do template**: dentro dos dois trabalhos não existe nenhum `.html`, `.css`,
  `.js` ou `.motion.json` — a instância é dado, não código;
- **Git**: `git diff --name-only HEAD --` sobre template, definição, registro, `tenants/`,
  `platform/src` e `tools/studio` devolve **zero arquivos** (`gitClean: true`).

`reuseUnchanged: true` resume a asserção. Nenhum dos seis procedimentos proibidos pela §18 N.3 foi
necessário, então a reutilização está homologada nesse critério.

## 4. Achados

- **A-01 (CTA redundante).** A cena 5 do template mantém a linha autoral `Conheça o` (elemento
  `s5-pre`, herdada do layout do candidato C) **e** um pill para o campo `cta-encerramento`, cujo
  default é "Conheça o sistema". Um valor que repita a marca — como "Conheca o Marca Salao" —
  produz "Conheça o / Marca Salão / Conheça o Marca Salão" na mesma cena. É escolha editorial, não
  defeito de código; a correção seria mexer no HTML da cena, o que a N.3 veta aqui. Ficou
  registrado para decisão do titular.
- **A-02 (mídia da área de clientes).** As únicas imagens dessa área são arte de story 1080×1920
  em bytes JPEG com extensão `.png`. A sonda desta fase (`runs/2026-12-07T0616Z-T-063-N-sonda-midia.txt`)
  mostrou que a rota oficial **aceita** esse arquivo (`valid: true`, `exitCode: 0`). A recusa aqui
  é de proveniência, não de validador.
- **A-03 (contagem de movimento).** 49 tweens e 37 asserções no candidato C contra 57 e 63 na
  preset, medidos por contagem de `gsap.*(`, `.to/.from/.fromTo/.set/.call(` e pelo campo
  `assertions` dos sidecars `.motion.json`. A missão citou outro número para o candidato C; o
  método de medição está no script para que qualquer estação reproduza o valor.
- **A-04 (lacuna para N.5).** Nenhuma camada amarra a extensão declarada ao subtipo realmente
  farejado: `PRESET_MEDIA_TYPE_MISMATCH` só pega bytes que não são imagem, então um JPEG nomeado
  `.png` passa pelo Studio e pelo verificador físico. "Arquivo inválido" da §18 N.5 fica sem recusa
  específica hoje — é insumo do T-065.
- **A-05 (`guardrails.json` existe em dois checkouts com conteúdos diferentes).** Uma
  investigação desta fase partiu de um `tenants/marca-salao/guardrails.json` de 1716 bytes
  **sem a seção `hyperframes`** e concluiu que a rota lia config desatualizada. A medição
  refutou a hipótese: o arquivo da worktree `feat/r42-presets-comerciais` tem 2197 bytes,
  está rastreado (`git status` limpo) e define `nativeProjectScope: internal-draft` com cinco
  hashes na allowlist — **nenhum deles** `c1efc9a4e426...`. O checkout principal está em
  `main` e tem outro blob no mesmo caminho. O bloqueio `TENANT_ALLOWLIST` é o comportamento
  projetado desde a Fase K (o hash canônico fica fora da allowlist do tenant de propósito, por
  separação de confiança), confirmado pelo CLI do próprio branch: `content:presets` →
  `projeto nativo not-allowlisted` + `[TEMPLATE_NOT_ALLOWLISTED]`. Regra prática registrada:
  antes de afirmar qualquer valor de configuração, imprimir `git rev-parse --show-toplevel`,
  `git rev-parse --abbrev-ref HEAD`, `git ls-files -s <arquivo>` e o tamanho real — caminho
  homônimo em outro branch não é a mesma fonte.

## 5. O que esta fase **não** fez

- **Nenhum render.** A §18 não pede render; render real é a Fase P (§20), com o teto de um render
  por execução quando a fase o solicitar. A exportação foi apenas projetada pela Fila de Produção.
- **Nenhum áudio, nenhuma publicação, nenhum agendamento.** VIDEO CLEAN preservado: narração
  continua texto separado em `preset-narracao.txt`; nenhuma faixa de áudio gerada.
- **Nenhuma allowlist tocada**, nenhum hash adicionado, nenhum guardrail enfraquecido.
- **Nenhuma aprovação declarada.** As duas instâncias provam comportamento mecânico; aprovação
  visual, editorial e comercial seguem com o titular.
- **N.4 e N.5** não foram executados aqui — vivem em T-064 e T-065.
- **Nada de PR, merge, sair de Draft, deploy, `frontend/dist`, banco paralelo ou alteração de
  `platform/`, `presets/`, `renderers/`, `tenants/`, Salão02, `#51`/`#58`/`#59` ou automações.**

## 6. Gates desta estação

| Gate | Resultado | Evidência |
|---|---|---|
| `python tools/ci_studio_preset_reuse_proof.py --port 8808` | `studio-preset-reuse CI HTTP proof ok` · 11 dimensões · 2 validações com `exitCode 0` · `reuseUnchanged: true` · `gitClean: true` · export bloqueado nos dois · `stageLeft: [false,false]` | `runs/2026-12-07T0611Z-T-063-N-reuse-proof-final.txt` (passe final na árvore commitada), `runs/2026-12-07T0612Z-T-063-N-reuse-proof.txt` |
| sonda de mídia (JPEG nomeado `.png` pela rota oficial) | `aceito: true`, `valid: true`, dims 1080×1920, magic `ffd8ff` — origem de A-02 e A-04 | `runs/2026-12-07T0616Z-T-063-N-sonda-midia.txt` |
| `python tools/ci_studio_presets_proof.py` (regressão K/L/M) | `studio-presets CI HTTP proof ok` | `runs/2026-12-07T0618Z-T-063-N-k-regressao.txt` |
| `npm test` (platform) | 1138 testes · 1131 pass · 0 fail · 7 skipped — banda igual às Fases I–M | `runs/2026-12-07T0618Z-T-063-N-npm-test.txt` |
| `npm run typecheck` + `npm run --silent content:presets` (platform) | typecheck rc 0; `identidade c1efc9a4e426c39d766728ba81d296c570e60f4681eb370ea57f37a6669b688a`, `projeto nativo not-allowlisted`, `escopo internal-draft`, `[TEMPLATE_NOT_ALLOWLISTED]` | `runs/2026-12-07T0618Z-T-063-N-platform-checks.txt` |
| `python tools/run_tests.py --fast` | APROVADO · 555 testes, 0 falhas, 0 erros, 3 pulados, 36 módulos (359,6 s) — banda idêntica à da Fase M | `runs/2026-12-07T0618Z-T-063-N-fast.txt`, `runs/2026-12-07T0601Z-T-063-N-fast.txt` |
| verificação de procedência do `guardrails.json` (A-05) | hipótese de config desatualizada **refutada** por medição nos dois checkouts | `runs/2026-12-07T0601Z-T-063-N-verificacao-allowlist.txt` |

Os nomes `…0612Z…`, `…0616Z…` e `…0618Z…` desta rodada adiantam o relógio: as metas foram criadas
entre 05:53Z e 05:59Z UTC (mtime). O desvio fica registrado aqui e em `fases/N.md` em vez de
renomear arquivos já referenciados; evidências novas usam UTC conferido.

## 7. Banda rápida

`python tools/run_tests.py --fast` na worktree, com `TEMP`/`TMP`/`TMPDIR` apontando para `.workspace/tmp/r42-n` (nenhum temporário fora de `<RAIZ>`):

```
[OK    ] fast   555 testes, 0 falhas, 0 erros, 3 pulados (356.918s, 36 modulos)
Resultado: APROVADO — 552/555 aprovados em 357.175s
```

A suíte foi executada duas vezes nesta estação (um job em segundo plano e um em primeiro plano) e os dois passes fecharam a mesma banda: **555 / 0 / 0 / 3 em 36 módulos**, iguais à Fase M. `archives: 0 masters fotografados, 0 restaurados, 0 descartados` confirma que a fase não tocou em arquivamento.
