# 10 — Roteiro de homologação do titular (QODER-06, ETAPAS Q/R humanos)

Nada aqui pode ser assinado por agente: aprovação visual, comercial e de reutilização são do titular (§4 e §31).
Este roteiro existe para que a homologação não dependa da boa vontade de nenhuma ferramenta.

Pré-requisito absoluto: **Onda 0 do `09-PLANO-FINALIZACAO-ONDAS.md`**. Se a estação estiver 252 commits atrás
**[medido]**, o painel e os gates respondem pela estação, não pelo produto — e as cinco inversões desta missão
foram exatamente isso.

---

## Passo 0 — Abrir o Studio sobre a base correta (5 min)

```bash
git -C <RAIZ> fetch origin --prune
git -C <RAIZ> status -sb            # deve sumir o "[behind N]"
python tools/video_studio.py --check --json
```

**O que olhar:** o campo `frontendBuild.ok` **dentro do JSON**, não só a frase de resumo. Medido nesta sessão:
`ready = all(item['ok'] for item in items)` em `tools/video_studio.py:665` (na `origin/main` e na branch) e
`frontendBuild` é campo irmão do `items`, não item **[medido]**. Ou seja: **"Ambiente pronto" não prova bundle
presente** (Q06-F12, P1). Na corrida feita na worktree limpa de `origin/main`, o `ready` deu `false` porque
`platformBuild` reprovou — a mesma ferramenta erra nos dois sentidos.

Aprovação aqui = **nenhuma**. É leitura de estado.

## Passo 1 — Cadastrar uma mídia real pela interface (o teste que ninguém passou)

1. Abra `http://127.0.0.1:<porta>` e tente anexar uma imagem e um vídeo a um preset.
2. Se a interface recusar ou não listar o arquivo, **isso é o achado, não o seu erro**.

**Critério de reprovação automática:** nenhum arquivo cadastrável → Q05-F20 (P1): UI e contrato de mídia usam
vocabulários disjuntos **[medido]**. A camada física de verificação (`verifyPresetMediaFiles`) existe, mas não tem
ponto de chamada de produção **[medido: importers apenas de teste, Q06-F03, P1]**, então o cadastro que passar
**não** foi validado por gate.

## Passo 2 — Conferir o catálogo e o único preset

| Pergunta | Onde ver | Fato medido |
| --- | --- | --- |
| Quantos presets existem? | `presets/` | 1 (`pc-saas-product-showcase`), e **0 arquivos em `origin/main`** **[medido]** — o catálogo só existe na branch |
| Ele é experimental? | `R42-FASE-G.md:280` | `status: "experimental"` **[lido]** |
| As mídias do preset têm proveniência? | allowlist `c1efc9a4…` | gate de proveniência é decisão pendente **[lido]** |

Aprovação aqui é **comercial**: "experimental" pode ser vitrine do Marca Salão?

## Passo 3 — Rodar uma entrega e inspecionar o artefato (exige autorização de render)

A política vigente está **na `origin/main`**, `AGENTS.md:123` ("Regra de produção: VIDEO CLEAN / narração
separada — 26/11/2026"), `:141` (`--clean` em `produce_video`/`render_pipeline`/`render_local`) e `:149`
(entrega sem áudio) **[medido]**. O `AGENTS.md` que este checkout traz ainda diz "vídeo sem áudio" no :123 — é o
texto velho da estação atrasada, não uma regra em vigor **[medido]**.

Checklist da entrega:

- [ ] `ffprobe -v error -show_streams -select_streams a artifact.mp4` **não** lista nenhuma faixa de áudio.
      Faixa silenciosa **não** é entrega VIDEO CLEAN.
- [ ] Existe narração em TXT separado em `04-legendas/`, em pt-BR, organizada por cenas e tempos.
- [ ] No modo `--clean`: sem legenda queimada e sem SRT como condição de conclusão (`AGENTS.md:141`/`:149`).
- [ ] O pacote tem `sha256` por entrada (`delivery_package.py:145/:422-441`) e o `delivery_verify.py:175/:251/:310`
      passou **[lido via inventário — nunca reexecutado nesta missão]**.
- [ ] O `release_check` chegou aos gates `unit_tests` e `e2e`. **Hoje ele não chega**: para no primeiro gate
      reprovado (`release_check.py:355/:367`, Q06-F06) **[medido]**. Ver matriz dos 9 gates, não o resumo.

## Passo 4 — Ver o portal de revisão com desconfiança calculada

O `05-review-portal/portal-data.json` desta estação tem **5 registros que passaram de `gerado` para `ausente`**,
com `generatedAt`, `byStatus`, `qaOk` e `reconciliados` anulados, escritos às `2026-12-08T03:34:35Z` **[medido]**
— autoria **[não comprovado]** (nenhum comando desta sessão os tocou; o tick agendado das 03:40Z foi consumido por
esta missão, Q06-F11).

**Antes de aprovar ou reprovar qualquer campanha pelo portal**, confira se a mídia existe em disco. As 84
`MIDIA_AUSENTE` + 8 `MIDIA_ORFA` do gate de entrega têm essa mesma dupla origem: parte é estado de estação
(caminhos `.workspace/archives/` que não viajam entre máquinas), parte é ausência real **[medido, Q06-F05/F16]**.

## Passo 5 — Decisões que nenhuma auditoria técnica pode tomar por você

| # | Decisão | Consequência se adiar |
| --- | --- | --- |
| 1 | Integrar (ou não) os **50 commits** de `origin/main..feat/r42` | a camada de preset continua existente só numa worktree suja |
| 2 | Destino versionado do mecanismo de continuidade (`qf.py` + suíte + estado) | outro clone não tem a espinha dorsal da continuidade **[medido: 0 arquivos versionados, Q06-F18]** |
| 3 | Versão das 8 mídias órfãs (arquivar, excluir, reintegrar) | o gate de higiene_git continua reprovando release |
| 4 | Plugar ou remover o enforcement de mídia (`verifyPresetMediaFiles`) | o gate continua decorativo |
| 5 | Allowlist de proveniência `c1efc9a4…` | nada bloqueia mídia de origem não declarada |
| 6 | Watchdog de posse do plano + chamar `recover()` | sessão fria retém o plano e só reiniciar o MCP destrava **[medido, Q05-F06]** |
| 7 | Renovar a atestação do plano de controle numa janela sem tick | `gate-check` devolve CLEAR com atestação inválida **[medido, Q05-F07]** |
| 8 | Autorizar uma render real e uma sessão de QA visual | Fases P/Q seguem "não iniciadas nesta estação" |

## Como registrar a aprovação

- **Aprovado** = frase explícita sua, com data, artefato (caminho + sha256) e o que exatamente foi aprovado
  (arte, legenda, reutilização comercial, entrega física). Validação técnica **não** equivale a aprovação humana
  quando esta é exigida (§4).
- Nada nesta missão altera posts publicados, não publica conteúdo, não agenda campanha, não faz deploy.

## O que este roteiro **não** prova

- Nenhuma renderização foi executada nesta estação **[medido por omissão]**.
- Nenhum teste dos 4 comandos oficiais cobriu asserção de `--clean`: estão no grupo render, fora do default
  **[medido, Q06-F14]**.
- As células "implementado" da matriz significam "código lido com caminho:linha", não "comportamento observado".
