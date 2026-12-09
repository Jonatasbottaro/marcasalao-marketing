# PR N-003 — estado real verificado no GitHub (02/12/2026, leituras 13:52Z–13:56Z)

## Identificação (MCP autenticado `list_pull_requests` + `pull_request_read get`)

| Campo | Valor |
| --- | --- |
| Número | **41** |
| URL | https://github.com/Jonatasbottaro/marcasalao-marketing/pull/41 |
| Base | `codex/nightly-consolidation-20261130` @ `577f63ab7cf7249ae35c531dec872d4c03aed101` |
| Head | `codex/n003-operational-readiness` @ `66ce21b00bb8890bd8afa76328f9e6e3561174c6` |
| Draft | **false** — divergência do requisito da missão (`Draft = true`) |
| Estado | `open`, `merged: false` |
| `mergeable_state` | `unstable` (jobs em curso; nenhuma falha) |
| Título atual | `Codex/n003 operational readiness` (padrão da web, não o acordado) |
| Corpo atual | **template vazio** do repositório, não o corpo consolidado da N-003 |
| Diff | 17 commits / 31 arquivos / +2.955 / −65 |
| Criação | 13:48:37Z pelo titular (`Jonatasbottaro`) pela interface web |
| Comentários | 2, ambos de bots |

## Checks do evento `pull_request` no head `66ce21b`

`GET /commits/66ce21b…/check-runs` → `total_count: 13`. Evento/nome confirmados por
`GET /actions/runs/{id}` (todos com `pull_requests: [41]`, `head_sha: 66ce21b`).

| Run | Workflow | Evento | Jobs | Estado |
| --- | --- | --- | --- | --- |
| `46895505478` | Validar contratos da platform | pull_request | Node 22/24 × Ubuntu/Windows | **4/4 `success`** |
| `46895505463` | Validar interface Astryx do Video Studio | pull_request | Ubuntu + Windows | 2 `in_progress` |
| `46895505494` | Validar render local de prova | pull_request | Ubuntu + Windows | 2 `in_progress` |
| `46895505495` | Validar motor HyperFrames | pull_request | Ubuntu + Windows | 2 `in_progress` |
| `46890133233` | Validar render local de prova | **push** | Ubuntu + Windows | 2 `in_progress` (13:18:52Z) |
| — | CodeRabbit | — | — | `completed` / `skipped` (repo < 10 estrelas) |

Previsão estrutural anterior **confirmada**: exatamente as 4 suítes esperadas; `temporal-pilot-ci`
e `video-preview` não dispararam. `platform-validation` corre pelo próprio yml alterado, não por
`platform/**` — seu verde não comprova build/typecheck de `platform/`.

## Revisões automatizadas no SHA exato

- Codex code review: `status: completed`, `has_any_findings: false`,
  `has_unresolved_findings: false`, commit `66ce21b` — comentário `#issuecomment-7347501770`.
- Codex security review: `status: null` (**não executada**).
- CodeRabbit: review pulado por política do serviço, não por defeito do diff.

## Ação humana pendente (única)

`update_pull_request` (draft `true`, título acordado, corpo consolidado com §4.2) **renderizou
formulário e não executou a escrita** — mesma exigência de Submit da criação. Leitura posterior
confirma `draft: false`, título padrão e `updated_at: 13:50:03Z` inalterado. O formulário de edição
da #41 está preparado; falta o Submit do titular. Nenhum commit, merge ou push foi feito.

Evidências brutas: `checks-66ce21b-v5.json`, `run-46895505478.json`, `run-46895505463.json`,
`run-46895505494.json`, `run-46895505495.json`, `run-46890133233.json`, `hdr-66ce-v5.txt`.
