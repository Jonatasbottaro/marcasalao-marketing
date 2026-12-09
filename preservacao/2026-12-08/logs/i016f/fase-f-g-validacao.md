# I-016F — Fases F+G: correções simples e validação final (05/12/2026)

Worktree: `<RAIZ>/.workspace/worktrees/i016f`, branch `docs/i016f-fechamento-homologacao`,
base `origin/main` `f8f12093a49cd02a463b8c8500ceb77bb446ed74`.

## Fase F — correções simples executadas (todas documentais, aditivas)

| # | Inconsistência comprovada | Correção | Evidência da comprovação |
| --- | --- | --- | --- |
| F1 | `PROXIMOS-PASSOS.md` cabeçalho: "PR própria ainda não aberta" (histórico como vigente) | Cabeçalho reescrito com base `f8f12093` + nota: PR #53 criada e mesclada em 2026-12-04T19:20:22Z (`b30e766`) | API do GitHub (Fase A): #53 `state: MERGED` |
| F2 | `RUNBOOK-OPERACIONAL.md` (HF-001): "env.sh sobrescreve HOME/USERPROFILE e quebra a identidade Git" | Nota datada 05/12/2026: o env.sh commitado NÃO redireciona HOME/USERPROFILE; regra de não fazer source interativo mantida pelos demais exports | `grep -n HOME\|USERPROFILE renderers/hyperframes/config/env.sh` → comentários normativos linhas 6–8 e 81 ("Nao sobrescreve HOME/USERPROFILE. O Chrome 158 trava…") |
| F3 | `ESTADO-ATUAL.md` cabeçalho de base ainda em `b30e766` (PRs #54/#55 não o atualizaram) | Cabeçalho atualizado para `f8f12093` com bases anteriores preservadas | `git show --stat 4351d20 f8f1209`: #54/#55 tocaram só os 3 docs de contexto, sem atualizar o cabeçalho de base |
| F4 | `ESTADO-ATUAL.md` §I-016: "render real segue não executado nesta estação" (superado pela D2) | Nota aditiva no topo da seção apontando a superação; texto original preservado | Complemento D2 §4: job `e9dbea10e478` completed |
| F5 | `PROXIMOS-PASSOS.md` §I-016 item 2: "Falta apenas a produção real" (superado) | Nota aditiva: item concluído pela D2 com evidência; original preservado | Idem F4 |

Nenhuma correção funcional de código além do teste de regressão da Fase B
(`EnvShNativeTempTest`, que protege conclusão comprovada, não altera produção).
Nada estrutural alterado; nenhum sandbox desativado; nenhuma dependência instalada
globalmente.

## Fase G — validação final (executada nesta missão)

| Verificação | Comando/método | Resultado |
| --- | --- | --- |
| Whitespace/conflict markers | `git diff --check` | limpo (rc=0) |
| Caminhos de máquina nos docs tocados | grep `C:/Users`, `C:\Users`, `/c/Users`, `Usuario` nos 8 docs | 0 ocorrências |
| Glifos inesperados (CJK/cirilico) em pt-BR | varredura unicode nos 8 docs + teste | 0 ocorrências |
| Links relativos dos docs tocados | script python (extrai `[..](..)`, resolve relativo, ignora http/âncora) | **468 links verificados, 0 quebrados** |
| Teste dirigido do módulo alterado | `python tools/tests/test_render_hyperframes.py -v` | **11 casos: 10 ok, 1 skip (symlink sem privilégio), 0 falhas** — log `fase-g-test-render-hyperframes.log` |
| Contratos de faixas do runner | `python tools/tests/test_run_tests.py` | **47 ok** — log `fase-g-test-run-tests.log` |
| Escopo do diff | `git status --short` | 7 modificados + 2 novos, todos esperados (lista abaixo) |

Arquivos no diff (escopo conferido):

```
 M docs/README.md
 M docs/contexto/ESTADO-ATUAL.md
 M docs/contexto/HANDOFF.md
 M docs/contexto/PROXIMOS-PASSOS.md
 M docs/governanca/MAPA-DOCUMENTAL.md
 M docs/migracao-hyperframes/RUNBOOK-OPERACIONAL.md
 M tools/tests/test_render_hyperframes.py
?? docs/auditorias/RELATORIO-FINAL-I-015-I-016-HOMOLOGACAO.md
?? docs/operacao/RUNBOOK-HYPERFRAMES-WINDOWS.md
```

**Não executados (proporcionalidade, instrução da missão):** tiers `--fast` e `--render`
completos; nenhum render novo (o render real já está comprovado na D2 e a missão proíbe
repetição). Resultados herdados de I-015/I-016/D2 permanecem identificados com seus SHAs
originais no relatório final §7; checks de CI de outro SHA não são tratados como validação
do commit novo — o CI da PR própria será apurado na Fase I.

**Verificação do runbook:** comandos conferidos contra o código nesta base —
`/api/export` e `/api/export/status?job=` existem em `tools/video_studio.py` (linhas 3937
e 3722); header Origin exigido (403 sem ele, medido na D2); nomes de artefatos
`<packageId>-primary-output.mp4` / `-narration-script.txt` conferidos no diretório real da
entrega; `bash.exe` portátil e FFmpeg conferidos nas fases A/C.