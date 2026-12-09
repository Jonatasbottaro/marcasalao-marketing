# Fase L (T-052) — observação in-flight, 07/12 04:18Z

Somente-leitura, sem reivindicar a fila e sem tocar `RUN.lock` de outra sessão. Gatilhado pelo
monitor que viu HEAD passar de `364f499` para `04cd3ed` enquanto `T-052` seguia `running`.

## Estado da trava

`sessionId=9b475a48…` · `runId=c0d770ab…` · `taskId=T-052` · `attemptId=d37bb479…` ·
`startedUtc=03:10:09Z` · `heartbeatUtc=04:14:10Z` → **4,0 min de idade** na medição das 04:18Z, dentro
do teto de 10 min do contrato. Diferente das Fases J e K, que estouraram (22m21s; 21m52s e 34m49s).
A fase já dura ~68 min sem reivindicação de qualquer tipo.

## O que o primeiro commit da L traz (diff `364f499..04cd3ed`, 11 arquivos, +1 667 / −53)

- **Suíte unitária apareceu**, exatamente onde a Fase K não tinha: `tools/tests/test_studio_preset_identity.py`
  (novo, 177 linhas; doc L:149 diz "unidade das funções puras da camada", doc L:129 reporta
  **15 testes, 0 falhas**). Registrado na partição rápida por `tools/run_tests.py`
  (`+ "test_studio_preset_identity"`) e a **contagem de bandas foi ajustada de propósito** em
  `tools/tests/test_run_tests.py` (doc L:135) — que é o mecanismo da casa para travar listas de
  módulos de teste. Isso responde parte da minha ressalva B da Fase K.
- Duas provas novas: `tools/ci_studio_preset_reopen_proof.py` (308 linhas) e
  `tools/ci_studio_preset_reopen_ui_proof.py` (353) — persistência e reabertura, com UI.
- `tools/studio_presets.py` +458 / `tools/studio/presets.js` +230 / `tools/video_studio.py` ±7.
- Docs: `R42-FASE-L.md` (175 linhas) + índices (`docs/README.md`, `MAPA-DOCUMENTAL.md`).

## Ressalva que se repete

**Nenhum arquivo em `.github/` foi tocado** — as duas provas de reabertura, assim como
`ci_studio_presets_proof.py` da Fase K, **não estão** em
`.github/workflows/local-render-validation.yml` (que elenca 9 `ci_*_proof.py`, linhas 723–755). Porta a
conferir quando alguém plugar: o workflow já reserva 8796–8810, e a K usou 8807 manualmente.

## Correção desta medição (04:19Z, 90 s depois) — a banda completa da L já está commitada

Escrevi "primeiro commit" quando na verdade três commits já existiam; HEAD avançou de `04cd3ed` para
`dbd3fc5` entre as duas leituras. Split temático, igual ao da Fase K:

| Commit (UTC−3) | Tipo | Conteúdo |
| --- | --- | --- |
| `52a0912` 01:17:51 | feat | persiste o vínculo do modelo no próprio trabalho (`studio_presets.py`, `presets.js`, `video_studio.py`) |
| `04cd3ed` 01:17:59 | test | as duas provas de reabertura (HTTP + navegador real) e a suíte `test_studio_preset_identity.py` |
| `dbd3fc5` 01:18:07 | docs | `R42-FASE-L.md` (175 linhas) + índices |

`git diff --name-only 364f499..HEAD -- tenants/` → **0 arquivos** em toda a banda da L. O que falta
para o fechamento é o rito da run (servidor encerrado, ledger `completed`, liberação da trava e o log
`…-T-052-L.md` com ou sem horário), não o código.


## Pendente para o fechamento da L

Confirmado nesta leitura: `git diff -- tenants/` **vazio**. Falta conferir no rito de fechamento: se a
reabertura mexe no hash derivado (e então se R-1 aparece com número), se a suíte entrou no `--fast`
medido, e como a trava foi registrada no log da run — a K registrou o resultado **sem horário**; a L ainda não escreveu log de
run nesta medição.

- Host: Escritorio · `<RAIZ>` = `C:/Users/Usuario/Documents/GitHub/marcasalao-marketing`.
- Sessão desta observação: `6dc80e5d-2e38-8666-bdf1-fe3a54abf888`.
- Evidência local de estação em `.workspace/logs/r42/runs/`; nada criado fora de `<RAIZ>`.
