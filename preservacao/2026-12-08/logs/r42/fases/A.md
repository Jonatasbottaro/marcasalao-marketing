# R4.2 — Fase A: preflight e isolamento

Execução: 2026-12-06, run do driver autônomo.
TaskFlow: `T-041` (attempt `372bd821-aa9d-4205-bc2d-bb025759335d`, v1), sessão `dbb94887-de43-4a0d-999c-05cb340554de`.
Fonte: `.workspace/tmp/r42/missao-r42-original.txt` §5, §5.1, §5.2, §3.1–§3.4.

## 1. Raiz oficial

`git rev-parse --show-toplevel` no checkout principal:

```
C:/Users/Usuario/Documents/GitHub/marcasalao-marketing
```

O checkout principal está sujo e atrasado, como previsto em §5. Nenhuma operação de
`pull`, `reset`, `clean`, `stash` ou troca de branch foi executada sobre ele.

```
## main...origin/main [behind 252]
 M tools/render_local.py
?? .qoder/
?? 02-reels-shorts/ns-001-reels-organizacao-agenda/editorial-v2/
?? 04-legendas/ns001_roteiro_001_v21_studio_bella.srt
?? 04-legendas/ns001_roteiro_001_v21_studio_bella_narracao.txt
?? 04-legendas/ns001_roteiro_001_v2_studio_bella.srt
?? 04-legendas/ns001_roteiro_001_v2_studio_bella_narracao.txt
?? skills-lock.json
```

`tools/render_local.py` modificado e os não rastreados acima pertencem a outras frentes;
preservados sem toque.

## 2. Remote e estado da main

```
origin  https://github.com/Jonatasbottaro/marcasalao-marketing.git (fetch/push)
git fetch origin --prune        # sem alterações de refs
git ls-remote origin refs/heads/main
6568f5fea6ce06ee35d98abaf50d990f2cf5ce27   refs/heads/main
```

`origin/main` local == remoto == `6568f5fe`, o merge da frente I-016F citado em §3.1.
A main **local** está em `7f1c7ffd` (252 atrás) e não foi atualizada, conforme §5.

## 3. PRs #58 e #59 (consulta somente leitura, via REST)

| PR | estado | draft | base | head (branch) | head SHA | mergeable_state |
| --- | --- | --- | --- | --- | --- | --- |
| #58 | open | true | `main` | `feat/r4-primeira-campanha-piloto` | `eb9c82640e5eb04aa97d352129ece625e0ec699b` | clean |
| #59 | open | true | `feat/r4-primeira-campanha-piloto` | `feat/r41-refinamento-motion-comercial` | `de128357cef1abe1258d091be3fda4f5bb6b4e45` | clean |

Confirmações:
- HEAD da #58 igual ao registrado em §3.2 (`eb9c8264…`) — **confere**.
- SHA completo pedido em §3.3 para `de12835` é `de128357cef1abe1258d091be3fda4f5bb6b4e45` — **confere**.
- A #59 está de fato empilhada sobre a branch da #58 (base = `feat/r4-primeira-campanha-piloto`).

### Ancestralidade real (não pressuposta)

```
git merge-base --is-ancestor eb9c8264… origin/main   → NÃO
git merge-base --is-ancestor de128357… origin/main   → NÃO
git merge-base --is-ancestor eb9c8264… de128357…     → SIM
```

Nenhuma das duas PRs está integrada na main. Cadeia confirmada:
`main → #58 (eb9c8264) → #59 (de128357)`.
Logo, pelo §5.1, a base da R4.2 é o **HEAD real da #59**, e a futura PR da R4.2 é
**empilhada sobre `feat/r41-refinamento-motion-comercial`** — não sobre a main.

## 4. Candidato C — integridade

Caminho: `C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/entregas/r41/02-candidato-c/candidato-c.mp4`

```
sha256sum → ae7919b1b6db41c4c87c1e1eaac77fdc49dba8eca93b7c6d28c1c3c9098484e5   (igual a §3.4)
size      → 2118133 B                                                          (igual a §3.4)
```

`ffprobe` portátil já existente em `.workspace/tools/ffmpeg/ffprobe.exe` (nada instalado):

```
codec_name=h264  width=1080  height=1920  r_frame_rate=30/1  nb_frames=750
duration=25.000000  size=2118133
faixas de áudio: 0
```

Todos os nove atributos de §3.4 conferem, inclusive HyperFrames 0.9.103 → política VIDEO
CLEAN respeitada no arquivo de referência (zero faixas de áudio). Nenhuma regeneração,
movimentação ou edição do candidato foi feita.

## 5. Worktrees e sessões ativas

`git worktree list --porcelain` antes desta fase: checkout principal + 30 worktrees auxiliares
(hf001/004/005/006, i001…i041, n001/003/004, ns001*, op24, op26, r4, r41).
**Não existia** `.workspace/worktrees/r42` nem branch `feat/r42-presets-comerciais`.

Sessões de chat ativas (consulta ao catálogo do harness): nenhuma relacionada à R4.2. A sessão
dona do plano (`3bcd1d6a…`, "Diagnóstico Chrome HyperFrames") está ociosa; o `taskflow_attach`
aceitou a continuação, o que por contrato não ocorre com tarefas ativas no plano antigo.
`taskflow_status` não mostrou item `running` em `R4.2 —` (40 concluídos, 22 pendentes).

## 6. Isolamento criado nesta fase

| Item | Valor |
| --- | --- |
| SHA da base | `de128357cef1abe1258d091be3fda4f5bb6b4e45` (HEAD da PR #59) |
| Branch | `feat/r42-presets-comerciais` (nova, criada nesta fase) |
| Worktree | `C:/Users/Usuario/Documents/GitHub/marcasalao-marketing/.workspace/worktrees/r42` |
| SHA inicial após o 1º commit | `fd35a183b2579c800239da69a177da6d1a5bf95d` |
| Comando | `git worktree add -b feat/r42-presets-comerciais <RAIZ>/.workspace/worktrees/r42 de128357…` |

Diretórios auxiliares (§5.2), todos dentro de `<RAIZ>`:
`.workspace/logs/r42/` (+ `fases/`, `runs/`), `.workspace/tmp/r42/`, `.workspace/entregas/r42/`.
Nenhuma branch remota duplicada da R4.1 foi apagada.

## 7. Conteúdo versionado nesta fase

Commit `fd35a18` (`docs(r42): promove missao e contrato do driver para docs/planejamento`),
2 arquivos, 2331 inserções:

- `docs/planejamento/R42-MISSAO-presets-comerciais.md` — cópia **byte a byte** da fonte
  (`sha256 0568c963e80d54547cf920bafce1f04a28ac9978575697bda990e342ee4c5376`, 2268 linhas).
- `docs/planejamento/R42-DRIVER.md` — contrato do driver promovido a canônico, com nota de
  portabilidade exigida pelo `AGENTS.md` (12/11/2026): `<RAIZ>` é resolvido por
  `git rev-parse --show-toplevel` em cada estação; o caminho literal na tabela de identidade é
  fato de estação, não autorização.

A cópia de trabalho `.workspace/logs/r42/DRIVER.md` recebeu a mesma nota, mantendo as duas
versões idênticas. Atualizar o `docs/governanca/MAPA-DOCUMENTAL.md` com essas entradas é
escopo da Fase T, não desta fase.

## 8. Estratégia de integração futura

1. Todo código, doc e teste da R4.2 vive na worktree/branch acima.
2. A PR da R4.2 será criada **Draft** na Fase U, com base `feat/r41-refinamento-motion-comercial`
   (empilhada sobre #59 → #58 → main), enquanto #58/#59 permanecerem abertas.
3. Se #59 for integrada antes da Fase U, reavaliar a base com ancestralidade comprovada e
   re-targetar; sem merge automático entre frentes.
4. Proibições permanentes seguem valendo: merge, sair de Draft, deploy, publicar/agendar,
   API paga, instalação global, enfraquecer validadores, tocar #51/#58/#59.

## 9. Dependências declaradas da fila `R4.2 —`

```
T-041 A [] → T-042 B [A] → T-043 C [B] → T-044 D [C]
T-045 E [C,D] → T-046 F [E] → T-047 G [F] → T-048 H [G]
T-049 I [F,H] → T-050 J [I] → T-051 K [J] → T-052 L [K] → T-053 M [L]
T-054 N [M] → T-055 O [N] → T-056 P [O] → T-057 Q [P] → T-058 R [Q]
T-059 S [R] → T-060 T [S] → T-061 U [T] → T-062 V [U]
```

Cadeia linear com dois pontos de convergência: E depende de C e D; I depende de F e H.

## 10. Pendências e observações honestas

- `ffprobe` não estava no PATH; foi usado o executável portátil já presente em
  `.workspace/tools/ffmpeg/`. Nada foi baixado ou instalado.
- O estado de CI das #58/#59 (4/4 aprovado, informado em §3.3) **não** foi reconsultado nesta
  fase; não é critério da Fase A. Qualquer decisão de empilhar sobre #59 na Fase U deve
  reconfirmar o estado real dos checks na data.
- A branch `feat/r42-presets-comerciais` existe apenas localmente nesta estação; push só na
  Fase U (a critério do contrato), nada foi enviado ao remoto nesta fase.
