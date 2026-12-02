# Homologação N-004 — prontidão de campanhas

Pacote de análise editorial e operacional produzido em 02/12/2026, em paralelo à operação técnica N-003, sem tocar em código, motor, CI, contratos ou `main`.

**Base:** `origin/main` @ `f07c1c9` · **Branch:** `codex/n004-campaign-readiness` · **Worktree:** `<RAIZ>/.workspace/worktrees/n004`

## Por onde começar

| Se você quer… | Leia |
| --- | --- |
| saber o que existe e em que estado | [INVENTARIO-CAMPANHAS.md](INVENTARIO-CAMPANHAS.md) |
| decidir qual peça é a NS-001 | [NS001-ANALISE-EDITORIAL.md](NS001-ANALISE-EDITORIAL.md) |
| entender por que a publicação está travada | [NS001-CTA-E-DESTINO.md](NS001-CTA-E-DESTINO.md) |
| conferir marca, cor e tipografia | [IDENTIDADE-MARCA-SALAO.md](IDENTIDADE-MARCA-SALAO.md) |
| escolher a narração da v2.8 | [NS001-NARRACAO-CORRIGIDA.md](NS001-NARRACAO-CORRIGIDA.md) |
| comparar destinos possíveis do CTA | [NS001-DESTINOS-MATRIZ.md](NS001-DESTINOS-MATRIZ.md) |
| decidir o que depende do titular | [DECISOES-HUMANAS-N004.md](DECISOES-HUMANAS-N004.md) |
| preparar a segunda marca | [MULTITRACK-HUB-HOMOLOGACAO.md](MULTITRACK-HUB-HOMOLOGACAO.md) |
| investigar o áudio silencioso | [BRIEFING-AUDIO-SILENCIOSO-N003.md](BRIEFING-AUDIO-SILENCIOSO-N003.md) |
| corrigir o `presentOnDisk` | [CONTRATO-DISPONIBILIDADE-MIDIA.md](CONTRATO-DISPONIBILIDADE-MIDIA.md) |
| revisar uma peça | [CHECKLIST-QA-EDITORIAL.md](CHECKLIST-QA-EDITORIAL.md) |
| executar a primeira homologação | [PLANO-PILOTO-OPERACIONAL.md](PLANO-PILOTO-OPERACIONAL.md) |
| ver tudo que falta, por severidade | [PENDENCIAS-E-DECISOES.md](PENDENCIAS-E-DECISOES.md) |
| retomar o trabalho | [HANDOFF-N004.md](HANDOFF-N004.md) |

## Três conclusões que resumem o pacote

1. **Existe peça suficiente para homologar sem produzir nada novo** — mas hoje "NS-001" designa três artefatos distintos (7 cenas/47 s, 4 cenas/22 s, 6 cenas/30 s) e nenhuma aprovação cobre o corte de 22 s.
2. **O bloqueio principal não é técnico.** O destino `/conheca-a-agenda` responde 404 e a raiz exibe "Meu Salão", planos pagos e claims vetados; a narração da v2.8 tem uma violação real de guardrail ("no-show").
3. **A versão mais nova não é a mais aprovada, e a mais aprovada não é a mais aderente à política.** A decisão de objeto (D-N1) é o que destrava o resto.
4. **Nenhum destino existente está aprovado.** A raiz responde 200 e viola cinco famílias de termos do próprio guardrail; a única rota desenhada para a campanha responde 404.
5. **Dois metadados respondem à pergunta errada:** `audioStreams: 1` não significa som, e `presentOnDisk: true` não significa disponível.

## Regras deste pacote

- Nenhum documento aqui aprova, publica ou agenda nada.
- Vídeo renderizado, `ok: true` e CI verde não são aprovação editorial.
- Itens de motor, gate e CI pertencem à N-003 e são citados apenas como dependência.
- Mídia em `.workspace/` é local por desenho; quando não está na estação, o documento diz isso.
