# A-06 — Mídias órfãs, veredito dos gates e reprodutibilidade (N-001, 01/12/2026)

Auditoria **somente leitura** da operação noturna N-001. Base: `origin/main` @
`f07c1c9aceb3f9f453147dd854c47973b088ba50`, worktree isolada em
`<RAIZ>/.workspace/worktrees/n001` (branch `codex/nightly-consolidation-20261130`).

**Nenhum arquivo foi movido, renomeado, copiado para fora da raiz ou excluído por esta
auditoria.** As classificações abaixo são propostas para decisão do titular.

- **Raiz real desta estação:** o valor de `git rev-parse --show-toplevel` no checkout principal
  desta máquina em 01/12/2026 (caminho local, deliberadamente não gravado aqui). O que vale em
  qualquer estação é a estrutura: `<RAIZ>/.workspace/archives/` e a worktree desta operação em
  `<RAIZ>/.workspace/worktrees/n001`.
- **Comandos executados:** `python tools/release_audit.py --strict --json` a partir da worktree e a
  partir do checkout principal (exit **1** nas execuções). Saídas congeladas, locais e ignoradas pelo
  Git:
  - `<RAIZ>/.workspace/logs/n001/release_audit-worktree-f07c1c9a.json` (strict, campo `root` = a
    worktree desta operação) e `<RAIZ>/.workspace/logs/n001/release_audit-2026-12-01.json` (strict,
    campo `root` = o checkout principal), gravadas às 00:02 de 01/12 durante a CP-07;
  - `<RAIZ>/.workspace/worktrees/n001/.workspace/logs/n001-cp08/`: `release_audit.json` (worktree,
    sem `--strict`), `release_audit_strict.json` (worktree, `--strict`) e `release_audit_mainroot.json`
    (checkout principal, sem `--strict`). Os bytes de `release_audit_strict.json` são **idênticos**
    aos do arquivo da CP-07 (SHA-256 começando em `11965327acee` nos dois), o que confirma que a
    reexecução reproduziu o resultado anterior.
  - Todas as execuções convergem: `ok: false`, **8 `MIDIA_ORFA` + 84 `MIDIA_AUSENTE`**.
  - `release_audit_mainarchives.json` registra a tentativa malsucedida de `--archives-dir` (o CLI não
    tem esse argumento), não um resultado.
  Também `ffprobe` portátil sobre os dois MP4 citados e varredura de `git ls-files` para o inventário
  de mídia versionada.
- **Descoberta estrutural que muda a leitura do gate:** o gate varre `.workspace/archives/`,
  que é **local por estação** e resolvido para a raiz do checkout **principal** mesmo quando o
  comando roda numa worktree (`tools/workspace_doctor.py:160` `_resolve_main_root` via
  `git rev-parse --git-common-dir`). O veredito, portanto, **não é função do conteúdo
  versionado**.

## 1. Anatomia do gate (o que ele realmente compara)

| Passo | Código | Efeito |
| --- | --- | --- |
| Conjunto "declarado" | `tools/workspace_doctor.py:455-460` + `:69` (`DELIVERIES_REL = 02-reels-shorts/deliveries`) | Só lê `manifest.json`/`derivatives.json` de **entregas versionadas** por tenant/slug |
| Conjunto "presente" | `tools/workspace_doctor.py:543-568` | Caminha `.workspace/archives/` sem seguir links/junções, com guarda de contenção |
| Extensões varridas | `tools/workspace_doctor.py:77` (`MEDIA_EXTENSIONS = (".mp4", ".png")`) | **`.jpg`, `.jpeg`, `.webp` e `.wav` são invisíveis ao gate** |
| Erro de órfã | `tools/workspace_doctor.py:581` | `MIDIA_ORFA` quando o arquivo em `archives/` não está no conjunto declarado |
| Consumo no release audit | `tools/release_audit.py:593` | `MIDIA_ORFA` vira **erro** no domínio `higiene_git` |

Consequência direta: um pacote de entrega **completo e manifestado dentro de
`.workspace/archives/`** é lido como órfão, porque o manifesto local do arquivo não entra no
conjunto declarado — só os da árvore versionada. É exatamente o caso das oito ocorrências.

## 2. As oito ocorrências sinalizadas

Todas sob `<RAIZ>/.workspace/archives/`, gravadas em 27/11/2026 pelas sessões
**Operação Resultado 23** e **Operação Resultado 24** (peças v2 da NS-001 / Studio Bella).
Bytes conferidos por SHA-256 local; os dois reels também por `ffprobe`.

| # | Arquivo | Tipo | Bytes | mtime (UTC) | SHA-256 (16) | Áudio |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | `operacao-resultado-23/entrega-piloto/criativo-03-reel/reel-instagram-9x16-sem-audio.mp4` | MP4 1080×1920@30 h264, 20,0 s | 140 kB | 2026-11-27 10:45 | `717b3ee0127188ee` | **0 faixas** |
| 2 | `operacao-resultado-24/delivery-v2/03-reel/reel-instagram-9x16.mp4` | MP4 1080×1920@30 h264, 19,0 s | 170 kB | 2026-11-27 12:11 | `208426e21ee3fcda` | **0 faixas** |
| 3 | `operacao-resultado-24/delivery-v2/review/board-carousel.png` | PNG de revisão | 90 kB | 2026-11-27 12:11 | `ea949cafed214915` | — |
| 4 | `operacao-resultado-24/delivery-v2/review/frame-2.png` | frame de conferência | ~10 kB | 2026-11-27 12:11 | `f3859bbb81873978` | — |
| 5 | `operacao-resultado-24/delivery-v2/review/frame-6.png` | frame de conferência | ~10 kB | 2026-11-27 12:11 | `9f9fcb4e804420db` | — |
| 6 | `operacao-resultado-24/delivery-v2/review/frame-11.png` | frame de conferência | ~10 kB | 2026-11-27 12:11 | `f5c0dd098db1d36b` | — |
| 7 | `operacao-resultado-24/delivery-v2/review/frame-16.png` | frame de conferência | ~10 kB | 2026-11-27 12:11 | `89e2e30e0636b94f` | — |
| 8 | `operacao-resultado-24/delivery-v2/review/storyboard-reel.png` | storyboard | 50 kB | 2026-11-27 12:11 | `fb551908ecdd4798` | — |

Ambos os reels estão **em conformidade com VIDEO CLEAN** (zero faixas de áudio, geometria
9:16@30 correta). Não são material a refazer.

### Contexto dos diretórios

`operacao-resultado-23/entrega-piloto/` contém `manifest.json`, `inventario-imagens.json` e
`relatorio-qualidade.md`; `operacao-resultado-24/delivery-v2/` contém `manifest.json` e a
página `review/review.html`. Ou seja: **há manifesto, ele só não é lido pelo gate.** Os dois
diretórios têm 34 arquivos no total.

### Cobertura cega do gate

Nos mesmos diretórios existem 6 criativos `.jpg` que o gate **nunca olha**
(`MEDIA_EXTENSIONS` só tem `.mp4`/`.png`): `criativo-01-imagem-estatica/seu-salao-mais-organizado-4x5.jpg`,
`criativo-02-carrossel/01-capa.jpg`, `02-horarios.jpg`, `03-status.jpg`, `04-convite.jpg` e
`delivery-v2/01-post-45/01-capa.jpg`, `02-carousel/01-c1.jpg`…`04-c4.jpg`. "Zero órfãs em `.jpg`"
não significa conformidade — significa ausência de varredura.

## 3. Classificação proposta (sem executar nada)

Categorias da missão: PRESERVE / ARCHIVE_AFTER_APPROVAL / REINTEGRATE_INTO_MANIFEST /
REMOVE_AFTER_APPROVAL / NEEDS_INVESTIGATION.

| # | Arquivo | Classificação | Justificativa |
| --- | --- | --- | --- |
| 1 | reel Op-23 | **REINTEGRATE_INTO_MANIFEST** | Entrega piloto manifestada localmente, vídeo conforme; falta ligá-la a um manifesto lido pelo gate (mover o pacote para `02-reels-shorts/deliveries/<tenant>/<slug>/` **ou** ampliar o coletor) |
| 2 | reel Op-24 | **REINTEGRATE_INTO_MANIFEST** | Idem; peça v2 em avaliação humana pendente (PR #34), logo não é lixo |
| 3–8 | 6 PNGs de `review/` | **ARCHIVE_AFTER_APPROVAL** | Artefatos de conferência derivados das peças v2; úteis até a aprovação estética/editorial, depois arquiváveis com registro |

Nenhuma ocorrência recebeu **REMOVE_AFTER_APPROVAL**: as oito pertencem a trabalho cuja revisão
humana ainda não foi concluída, e a regra permanente do projeto é preservar histórico e
evidências de campanha.

## 4. Por que o `release_audit` está vermelho — e o que isso não significa

Veredito executado na base `f07c1c9a`:

```
ok: false
domains: ok 6 · warn 1 · fail 1
problems: 8 errors · 84 warnings
tenants: 5/5 validos · campanhas: 14 (deliveries/packages/derivatives failed = 0)
```

- **`higiene_git` (fail):** os 8 `MIDIA_ORFA` da tabela — **todos de outras sessões**, todos em
  `.workspace/` local, **nenhum gerado por esta operação**.
- **`derivados_multiformato` (warn):** 84 `MIDIA_AUSENTE` — mídias **declaradas** em manifestos
  versionados que não existem nesta estação, porque o binário renderizado vive em
  `.workspace/archives/` (não versionado). É o espelho do item anterior: a máquina que produziu
  a entrega tem os arquivos; esta não tem.
- **Reprodutibilidade:** num clone limpo, `archives/` está vazio → 0 `MIDIA_ORFA` e os mesmos 84
  `MIDIA_AUSENTE`. Logo o campo `errors` do gate **muda conforme a estação** e não pode ser usado
  como prova de integridade do repositório. Isso é defeito de design do gate (dependência de
  estado local), não regressão da pilha.
- A política de "não enfraquecer teste para obter verde" foi respeitada: **nenhum arquivo foi
  apagado** para o gate passar, e nenhuma asserção foi alterada nesta operação.

Registros correlatos: §7.8 de [../governanca/CI-E-PRS.md](../governanca/CI-E-PRS.md);
[../contexto/ESTADO-ATUAL.md](../contexto/ESTADO-ATUAL.md) (seção N-001).

## 5. Inventário mais estrito de mídia versionada (definição própria desta auditoria)

Pergunta diferente da que o gate responde: *que mídia **versionada** não é referenciada por
nenhum JSON versionado?* Método: `git ls-files` filtrado por extensão de mídia, contra todos os
caminhos/base-names citados em `*.json` versionados (fora de `.agents/`).

- **240** arquivos de mídia versionados (excluído `.agents/`); **54** sem qualquer referência em
  JSON versionado. (Incluindo `.agents/` seriam 121 de 308 — 67 deles são assets de skills de
  terceiros e não entregáveis do projeto.)

| Grupo | Qtd | Natureza provável |
| --- | --- | --- |
| `marcas/marcasalao/posts/**` | 13 | artes publicadas no Postiz — rastreabilidade por ID remoto, não por manifesto local |
| `00-briefings/campanhas/NS-001/**` | 11 | evidências e capturas de briefing |
| `marcas/multitrackhub/posts/**` | 7 | idem Marca Salão, marca Multitrack Hub |
| `renderers/hyperframes/deliverables/**` | 5 | saídas de prova do motor, documentadas no README do renderer |
| `02-reels-shorts/ns-001-.../resultado-03/**` | 3 | resultado intermediário de rodada editorial |
| `marcas/multitrackhub/comfyui/**`, `identidade-visual/**` | 6 | material de marca/procedência ComfyUI |
| `01-insta-stories/0{1..7}_*.png` | 7 | capturas de produto usadas como matéria-prima |
| `02-reels-shorts/ns-001-.../editorial-v27/**`, `marcas/marcasalao/comfyui/**` | 2 | artefatos de rodada e de integração |

Leitura honesta: a maioria **não é defeito** — manifestos cobrem apenas o caminho da fábrica de
vídeo; artes de rede, capturas e evidências de briefing nunca tiveram contrato de manifesto, e
`renderers/hyperframes/deliverables/` é saída de teste descrita no próprio README. O que a
contagem revela é que **não existe um inventário unificado de mídia versionada**, então "mídia
órfã" hoje significa apenas "fora do caminho da fábrica". Proposta (sem executar): um
`tools/media_inventory.py` gerando `02-reels-shorts/media-inventory.json` com SHA-256 por grupo,
para o gate poder distinguir *órfão* de *não-gerido-por-manifesto*.

## 6. Pendências que ficam para o titular

1. Decidir o destino das 8 ocorrências (§3): reintegrar Op-23/Op-24 aos manifestos lidos pelo
   gate, arquivar os 6 PNGs de revisão após a aprovação das peças v2, ou manter como estão.
2. Decidir se o gate passa a ler manifestos locais de `.workspace/archives/` (elimina o falso
   positivo estrutural) e se `MEDIA_EXTENSIONS` deve incluir `.jpg`/`.webp`.
3. Autorizar (ou não) a criação do inventário unificado de mídia versionada (§5).
4. Aceitar que `release_check`/`release_audit` continuam vermelhos **nesta estação** enquanto as
   mídias aguardarem decisão, sem que isso indique regressão da pilha integrada.
