# Preservação pré-formatação — 2026-12-08 (MKT-BACKUP-01)

Branch `backup/pre-format-2026-12-08`, base `6568f5f` (ponta publicada da `main`).
Conteúdo copiado de `<RAIZ>/.workspace/`, que **não** sincroniza por Git por desenho.

- **Arquivos:** 2.551
- **Bytes:** 53.649.056
- **Hash por arquivo:** `MANIFESTO.sha256` (formato `sha256  bytes  caminho`, gerado por comando)

## O que há aqui

| Diretório | Origem nesta estação | Conteúdo |
| --- | --- | --- |
| `logs/` | `<RAIZ>/.workspace/logs/` | relatórios de missão, pareceres, evidências de gates, roteiros de prova, scripts de execução, capturas PNG |
| `studio/principal/` | `<RAIZ>/.workspace/studio/` | trabalhos do Video Studio do checkout principal (46 arquivos) |
| `studio/hf01/` | worktree `hf01` | jornada HF-FIRST-01: MP4 1080×1920/30fps/14s, narração TXT, manifestos, ZIP |
| `studio/n003/` | worktree `n003` | estado de Studio da missão N-003 (1.000 arquivos) |
| `studio/f00c/`, `studio/r42/` | worktrees respectivas | trabalho parcial dessas áreas |
| `archives/` | `<RAIZ>/.workspace/archives/` | evidências preservadas de missões + cópia bruta do estado sujo de `f00c` |
| `entregas/` | `<RAIZ>/.workspace/entregas/` | pacotes de entrega R4.1 (MP4, manifestos, roteiro, comparativo) |

## O que NÃO está aqui, e por quê

Medido na origem nesta estação:

| Item | Volume | Motivo da exclusão | Como recuperar |
| --- | --- | --- | --- |
| `logs/**/*.log` | 526 arquivos, 51.840.547 B | saída bruta de comando; redundante com os relatórios `.md`/`.json` que citam os mesmos números | só por reexecução do comando; **perda aceita e registrada** |
| `logs/**/*.err` | 49 arquivos, 321.073 B | stderr bruto | idem |
| `logs/**/*.dmp` | 6 arquivos, 1.013.632 B | despejos de crash do Chrome | nenhum; não são material de projeto |
| `.workspace/tools/` | 1.861 MB | binários portáteis rebaixáveis (ffmpeg, node, node22, gitbash, java, pyvenv, pw-browsers) | `docs/operacao/RESTAURACAO-POS-FORMATACAO.md`, seção ambiente |
| `.workspace/clones/` | 2.610 MB | clone auxiliar do repositório **Salao02**, que tem remoto próprio | `git clone` do remoto Salao02 |
| `.workspace/tmp/` | 2.095 MB | rascunhos, baselines, candidatos de render de missões encerradas | não recuperável; **classificado descartável**, ver `04-INVENTARIO-WORKSPACE.md` |
| `.workspace/worktrees/` | 12 GB | 34 checkouts auxiliares | o **conteúdo único** de cada uma está em branch publicada (lista em `06-MATRIZ-FINAL.md`); a árvore se recria com `git worktree add` |

## Limitação declarada

Este branch preserva **texto, dados, hashes e mídia pequena**. Não substitui backup externo do
que ficou de fora da tabela acima. Enquanto o titular não designar destino externo, o material
excluído permanece classificado `PENDENTE DE BACKUP EXTERNO` ou `DESCARTAVEL_COMPROVADO`, conforme
a matriz final.
