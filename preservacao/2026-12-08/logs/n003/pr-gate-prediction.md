# Predição de gates `pull_request` para o head `66ce21b` (lida 13:28Z, antes do Submit)

Método: `git diff --name-only 577f63ab..HEAD` (31 arquivos) cruzado com o bloco `on.pull_request.paths`
de cada workflow em `.github/workflows/`. Nenhum check de `pull_request` existe ainda — a PR não foi
criada; isto é previsão estrutural, não resultado.

| Workflow | Gatilho `pull_request` | Caminhos no diff | Esperado |
| --- | --- | --- | --- |
| `hyperframes-validation.yml` | `on.pull_request:` **sem** filtro de paths | — | **corre** (matriz de SO) |
| `local-render-validation.yml` | paths incluem `tools/**`, `docs/**`, o próprio arquivo | 12 `tools/**`, 15 `docs/**`, o próprio yml | **corre** (Ubuntu + Windows, `timeout-minutes: 90`) |
| `studio-frontend-ci.yml` | `tools/video_studio.py`, `tools/tests/ci_studio_astryx_browser.py`, o próprio yml | os três presentes | **corre** |
| `platform-validation.yml` | `platform/**` **e** `.github/workflows/platform-validation.yml` | só o yml (nenhum arquivo em `platform/**`) | **corre** por causa do próprio workflow — achado desta leitura |
| `temporal-pilot-ci.yml` | `orchestration/temporal/**`, doc TEMPORAL-01, o próprio yml | nenhum | **não corre** |
| `video-preview.yml` | sem `pull_request` (só `push` de MP4 e `release`) | — | **não corre** |

Consequência prática: a PR nasce com **quatro** suítes de `pull_request`, e a de `platform` roda por
uma mudança de arquivo de workflow, não por código de `platform/`. Isso é coerente com a política de
paths, mas significa que o verde de `platform-validation` nesta PR **não** valida build/typecheck de
`platform/` — que também não foi compilado nesta estação (declarado no corpo da PR §5).

## Estado dos checks de push no head `66ce21b`

Leitura REST não autenticada, 13:28Z: `total_count: 2` — Ubuntu e Windows **`in_progress`**
(run `46890133233`, `event: push`, `pull_requests: []`). Sem falha; sem veredito; nenhum
`pull_request` ainda.
