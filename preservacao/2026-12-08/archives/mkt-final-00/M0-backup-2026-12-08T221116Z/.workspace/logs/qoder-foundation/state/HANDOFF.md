# HANDOFF de continuidade — estado vivo

Atualizado por `qf.py state-write` (a fonte canônica é `CURRENT-STATE.json`; este arquivo é a versão
legível). Última sessão dona: `30051992-5fc6-4e1f-918b-e375f352f681`, run `qoder02-fundacao`.

## Onde a execução está

Missão QODER-02 (fundação) encerrando: mecanismo construído, homologado e fila publicada. As ETAPAS
A–M estão concluídas; falta apenas a liberação da trava e o relatório final ao titular.

## Próxima tarefa elegível

`Q03 — N.0 revalidar reuse do preset` — P0, `lane=r42-fila`, `status=partial`, sem dependências,
`authorization` válida. **Única elegível** no momento (`eligibleCount: 1`).

Comando canônico de eleição (determinístico):

```bash
QF=<RAIZ>/.workspace/logs/qoder-foundation/continuity/qf.py
python "$QF" --root <RAIZ>/.workspace/logs/qoder-foundation/state backlog-next \
  --file <RAIZ>/.workspace/logs/qoder-foundation/state/BACKLOG.json
```

## Por que as outras não

- `N.4`, `N.5` dependem de `N.0` (ainda não `completed`).
- `O` depende de `N.4` + `N.5`; `P` de `O`; `Q` de `P`; `R`/`S`/`T`/`U`/`V` em cadeia.
- `P`, `Q`, `V` estão `needs_human`: aprovação visual, editorial e comercial pertencem ao titular.
- Os 32 itens de `lane=backlog-tecnico` têm `authorization=proposed` — são **candidatos**, não trabalho.

## Estado do ambiente

- Branch `main` local `7f1c7ff` (0 à frente / 252 atrás), **deliberadamente** não atualizada.
- Área suja é pré-existente à missão: `M tools/render_local.py` + não rastreados (`.qoder/`,
  `skills-lock.json`, 4× `04-legendas/ns001_*`, `editorial-v2/`). A fundação não tocou em nada.
- Worktree da R4.2: `.workspace/worktrees/r42` → `origin/feat/r42-presets-comerciais` `1b2cdbe` (+50).
- Automação antiga `5d018f81` segue `enabled:false`.

## Bloqueios conhecidos (não são tentativas de run)

| Item | Estado | Ação necessária |
| --- | --- | --- |
| P / Q / V | `needs_human` | decisão do titular sobre aprovação visual, editorial e comercial |
| N.4 navegador / render real | `blocked` | a estação aborta Chrome em automação e janelas de background derrubaram o servidor; exige 1-clique do titular ou ambiente de teste estável |
| Allowlist global (hash `c1efc9a4…` fora) | dependente de titular | adicionar hash é decisão humana; o run nunca faz isso |
| Fundação não versionada (`qf.py`, `BACKLOG.json` só em `.workspace/`) | dependente de titular | commit autorizado em `tools/qoder_continuity.py` + `docs/planejamento/QODER-03-DRIVER.md` para portabilidade entre estações |

## Comandos de verificação rápida

```bash
python "$QF" --root <RAIZ>/.workspace/tmp/qoder02 lock-status
python "$QF" --root <RAIZ>/.workspace/logs/qoder03/state state-read
python "$QF" --root <RAIZ>/.workspace/logs/qoder03/state breaker-status
python "$QF" --root <RAIZ>/.workspace/logs/qoder03/state history-read --tail 5
```
