# Homologação N-004 — prontidão de campanhas

Pacote de análise editorial e operacional produzido em 02/12/2026, em paralelo à operação técnica N-003, sem tocar em código, motor, CI, contratos ou `main`. Esta é a **rodada de fechamento**: revisão dos 15 documentos anteriores, correção de inconsistências, comparação final da NS-001 e preparação da PR.

**Base:** `origin/main` @ `f07c1c9` · **Branch:** `codex/n004-campaign-readiness` · **Worktree:** `<RAIZ>/.workspace/worktrees/n004`

## Estado desta rodada (02/12/2026)

- **Correção material:** o pacote anterior dizia que a v1 tinha mídia e que a v2.7/v2.8 não tinham. A verificação encontrou o oposto — **a v1 está ausente** e os masters de **v2 a v2.8 estão presentes** (local-only). Ver [NS001-COMPARACAO-FINAL.md](NS001-COMPARACAO-FINAL.md) §2.
- **Narração:** a v2.8 original tem "no-show" na fala; o `_final` tem a fala limpa e mantém o termo apenas numa anotação técnica. As três propostas (P-A/P-B/P-C) foram revalidadas com 0 violações.
- **PR:** não existe PR para esta head. A criação depende de sessão autenticada no GitHub; o bloqueio está registrado em [HANDOFF-N004.md](HANDOFF-N004.md) §4, com o corpo pronto em [PR-BODY.md](PR-BODY.md).
- **Nada foi aprovado, publicado, agendado ou renderizado** por esta operação.

### Rodada 3 — encerramento (02/12/2026)

O titular registrou orientação de trabalho: **v2.8 como candidata prioritária**, **P-A como primeira opção de narração**, **v1 preservada** como versão historicamente aprovada, **nada publicado automaticamente**. A orientação está registrada como **recomendação pendente**, não como D-N1 aprovada.

A preparação da ficha encontrou um bloqueio que as rodadas anteriores não tinham visto, porque todas auditavam texto e nenhuma auditava pixels:

- **"No-show" aparece em 144 px** na cena 2 — é o maior texto da peça e é termo vetado pelo guardrail do próprio tenant;
- **chips "A pagar" e "Pago"** aparecem nos cartões — UI de pagamento, vetada por `guardrails.json` e pelo `frame.md`;
- **"Studio Bella – Demonstração"** aparece em tela cheia na cena 3 — D-N4 só tratava da fala.

Consequência: a v2.8 continua sendo a base técnica correta (única aderente a VIDEO CLEAN, master íntegro, reexecução determinística), mas **não é homologável como está**. Detalhe em [NS001-AVALIACAO-EDITORIAL-V28.md](NS001-AVALIACAO-EDITORIAL-V28.md) §2 e §8.

## Por onde começar

| Se você quer… | Leia |
| --- | --- |
| ver o resultado completo, seção A–O | [RELATORIO-FINAL-N004.md](RELATORIO-FINAL-N004.md) |
| saber o que existe e em que estado | [INVENTARIO-CAMPANHAS.md](INVENTARIO-CAMPANHAS.md) |
| decidir qual peça é a NS-001 | [NS001-COMPARACAO-FINAL.md](NS001-COMPARACAO-FINAL.md) |
| conferir a candidata item por item | [NS001-FICHA-HOMOLOGACAO-V28.md](NS001-FICHA-HOMOLOGACAO-V28.md) |
| ler o parecer editorial e visual da v2.8 | [NS001-AVALIACAO-EDITORIAL-V28.md](NS001-AVALIACAO-EDITORIAL-V28.md) |
| planejar a correção para a v2.9 | [NS001-PLANO-PRODUCAO-V29.md](NS001-PLANO-PRODUCAO-V29.md) |
| ver o que a v2.9 produziu e como foi medida | [NS001-HOMOLOGACAO-V29.md](NS001-HOMOLOGACAO-V29.md) |
| ver o refinamento visual da v2.9.1 e seu master | [NS001-HOMOLOGACAO-V291.md](NS001-HOMOLOGACAO-V291.md) |
| entender a análise detalhada da NS-001 | [NS001-ANALISE-EDITORIAL.md](NS001-ANALISE-EDITORIAL.md) |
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
| abrir a PR | [PR-BODY.md](PR-BODY.md) |

## Seis conclusões que resumem o pacote

1. **Existe peça suficiente para homologar sem produzir nada novo** — mas hoje "NS-001" designa três artefatos distintos (7 cenas/47 s, 4 cenas/22 s, 6 cenas/30 s) e nenhuma aprovação cobre o corte de 22 s.
2. **A disponibilidade de mídia está invertida em relação ao relato anterior:** a v1, única aprovada, não tem master nesta estação; v2.7 e v2.8 têm, com hash conferido. Nenhum MP4 é versionado.
3. **O bloqueio principal não é técnico.** O destino `/conheca-a-agenda` responde 404 e a raiz exibe "Meu Salão", planos pagos e claims vetados. E o próprio master da candidata carrega, na imagem, um termo vetado em 144 px ("No-show") e chips de pagamento.
4. **A versão mais nova não é a mais aprovada, e a mais aprovada não é a mais aderente à política.** A decisão de objeto (D-N1) é o que destrava o resto.
5. **Nenhum destino existente está aprovado.** A raiz responde 200 e viola cinco famílias de termos do próprio guardrail; a única rota desenhada para a campanha responde 404.
6. **Dois metadados respondem à pergunta errada:** `audioStreams: 1` não significa som, e `presentOnDisk: true` não significa disponível.

## Regras deste pacote

- Nenhum documento aqui aprova, publica ou agenda nada.
- Vídeo renderizado, `ok: true` e CI verde não são aprovação editorial.
- Itens de motor, gate e CI pertencem à N-003 e são citados apenas como dependência.
- Mídia em `.workspace/` é local por desenho; quando não está na estação, o documento diz isso e registra a data da verificação.
- Nenhum caminho absoluto de máquina é usado como definição de raiz: `<RAIZ>` é o checkout local.
