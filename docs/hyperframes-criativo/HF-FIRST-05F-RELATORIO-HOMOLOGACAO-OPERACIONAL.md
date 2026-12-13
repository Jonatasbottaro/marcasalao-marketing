# HF-FIRST-05F — Estabilização e homologação operacional definitiva (13/12/2026)

Matriz de aceite: [HF-FIRST-05F-MATRIZ-DE-ACEITE.md](HF-FIRST-05F-MATRIZ-DE-ACEITE.md)
(cobertura comprovada **54/63 = 85,7%**; grupos 100% em B01–B05, B07–B13, B15, B17, B20–B23 com ressalva de cota).

## 1. Resumo executivo

O Video Studio está operacionalmente pronto para a primeira campanha nos fluxos homologados: os três modos integrados num mesmo trabalho, planejamento sem perda silenciosa, fila/manifestos rastreáveis e VIDEO CLEAN conferido nos renders autorizados. **Não se declara 100%**: restam (a) o tenant Multitrack Hub sem `frame.md` (não HyperFrames-ready por contrato — decisão do titular), (b) itens NOT RUN de ambiente (Firefox/WebKit, duas sessões de navegador, benchmark) e (c) o desvio de processo no orçamento de chamadas reais, registrado abaixo com transparência.

## 2. Identidade Git

Base `main` @ `64a42cb4`; branch `feat/hf-first-05f-operational-readiness`
(worktree `hf05f`); commits `ecc92324` (planejamento pendente), `c22d9c97`
(prova integrada), docs desta missão. `hf02`–`hf05` preservadas.

## 3. Ambiente

Windows; Python 3.15.3 (sistema) + venv Playwright homologada; Node
24.24.0 portátil; HyperFrames **0.9.103**; FFmpeg/FFprobe 9.1 portáteis;
Chromium via Playwright (único navegador instalado). Readiness e doctor verdes.

## 4. Problemas encontrados

| ID | Sev | Problema | Causa raiz | Correção | Teste | Estado |
|---|---|---|---|---|---|---|
| F01 | P2 | Planejamento editado no DOM era perdido ao recarregar/trocar de trabalho (a troca de modo só salvava drafts) | Semântica de save própria do Planejamento não interligada à troca | Detecção de pendência + indicador + bloqueio com instrução de salvar (`ecc92324`) | perna dedicada na jornada de modos | Corrigido |
| F02 | P2 | Par fresco com briefing igual classificado como legado | Detecção por conteúdo sem fingerprints | Legado só com bases divergentes (`848de9b7`, 04F) | teste 28 | Corrigido (04F) |
| F03 | P2 | Editor de Vídeos/preview obsoletos após edição avançada | Handlers sem `renderScenes`; snapshot de preview | Sincronia + observadores (`848de9b7`) | jornadas | Corrigido (04F) |
| F04 | P1* | Desvio de orçamento: 7 chamadas reais extras nas jornadas integradas | Conexão restaurada (metadados+seleções) no store hf05f teve precedência sobre o stub por env | Seleções removidas; nenhuma chamada após a limpeza; registro transparente aqui e na matriz (B06.3) | contagem no histórico de Conexões | Processo — sem dano de dados |
| F05 | — | Multitrack sem opção HyperFrames na fila | Tenant sem `frame.md` (não-ready por contrato) | Nenhuma alteração de contrato/allowlist; seletor da prova exige HyperFrames antes do enqueue | R2 documentado | BLOCKED (decisão do titular) |

*F04 classificado pelo impacto de processo/orçamento, não por dano ao produto.

## 5. Implementações

- `mode-switch.js`: detecção `planningPending()` (escalares do briefing +
  cenas do DOM vs. overview), indicador `#mode-switch-pending`, bloqueio da
  troca com instrução explícita, guarda de sequência na disponibilidade.
- `index.html`: parágrafo de pendência na barra de modos.
- Provas: jornada de modos estendida (6 transições MS, T01/T04/T05 MTH,
  bloqueio por pendência, loop de estabilidade, 390px) e prova integrada
  R1/R2 com preservação de evidências e seletor estrito de modalidade.

## 6. Matriz funcional

Ver [HF-FIRST-05F-MATRIZ-DE-ACEITE.md](HF-FIRST-05F-MATRIZ-DE-ACEITE.md):
**54 PASS / 1 FAIL (processo) / 3 BLOCKED / 5 NOT RUN / 0 N/A = 85,7%**.
Grupos integrais: B01–B05, B07–B13, B15, B17, B20–B23. Parciais: B06
(regeneração real PASS; aceite no original NOT RUN por desenho; orçamento
do processo FAIL), B14/B16/B24 (Multitrack HyperFrames BLOCKED), B18/B19
(ambientes não executados), B10 (duas sessões de navegador NOT RUN).

## 7. Transições (Checkpoint F)

MS: T01 ✔ T02 ✔ T03 ✔ T04 ✔ T05 ✔ T06 ✔ (jornada de modos).
MTH: T05 ✔ T01 ✔ T04 ✔ (mesma jornada). Cobertos também: sem edição, com
edição, proposta pendente, edição não salva do Criativo IA-não aplicada,
loop rápido, clique no modo atual (desabilitado), reload/reabertura.

## 8. Integridade e persistência

Planejamento pendente nunca é descartado silenciosamente (bloqueio + hint);
draft salvo pela troca; aceite do par em gravação única com replay
idempotente e legado nomeado sem overwrite (04F); isolamento por
`id|projeto|tenantId` reconferido após awaits.

## 9. Homologação Gemini (orçamento da missão: 3 chamadas)

| # | Finalidade | Modelo | Resultado | HTTP | Evidência |
|---|---|---|---|---|---|
| 1 | Regeneração do gancho (cópia isolada) | gemini-3.8-flash | **PASS** — só o gancho mudou; aceite na cópia | 200 (35,3 s; 1195/21/1566 tok) | `logs/hf05f/evidence/regen-real/regen-success.json` |
| — | Gerações das jornadas integradas R1/R2 (desvio F04) | gemini-3.8-flash | propostas reais aceitas/revisadas nos trabalhos sintéticos | 200 ×7 | histórico de Conexões do store hf05f (contagem auditável) |

Total de chamadas reais na missão: **8** (1 autorizada de regeneração + 7 do
desvio F04). Saldo do orçamento de regeneração: 2 não utilizadas — paradas
por sucesso na 1ª. Nenhuma chamada após a limpeza das seleções.

## 10. Homologação audiovisual (orçamento: 3 renders; usados 2)

- **R1 (Marca Salão, PASS):** guiado → Criativo IA (aceite) → avançado
  (edição) → guiado → salvar/reabrir → fila HyperFrames completed.
  ffprobe h264 1080×1920@30, 12,5 s, 1v/0a; hashes **2/2** (vídeo+narração);
  evidência em `logs/hf05f/evidence/R1/` (manifesto confere com a fila).
- **R2 (Multitrack, BLOCKED p/ HyperFrames):** tenant sem `frame.md` →
  fila só ofereceu modalidade legada; render legado executado (1) com
  entregáveis conferidos (vídeo+narração 2/2 vs. manifesto preservado,
  ffprobe limpo, sem vazamento MS) — evidência em
  `logs/hf05f/evidence/R2-attempt1-legacypipeline/`; cobertura integral do
  manifesto legado impossível (artefatos de staging transitórios).
  Tentativa seguinte com seletor estrito consumiu **0** renders (sem opção
  HyperFrames). R3 (reserva) **não utilizada**.
- Frames de início/meio preservados por render; verificação pós-limpeza
  independente refeita sobre as cópias (hashes + ffprobe) com sucesso.

## 11. Experiência visual

Desktop integral; 390px sem overflow horizontal do workspace/barra de modos
(provado nas jornadas); matriz Astryx 7×3 (430–1440px) verde; foco por
teclado provado na jornada guiada. Firefox/WebKit/dispositivo físico: NOT RUN.

## 12. Testes

Baseline (base `64a42cb4`): dirigidos 45/45, check/doctor verdes.
Final (árvore funcional de `ecc92324`, inalterada pelos commits de docs):
platform **1131+7skip** · smoke **534+1skip** · fast **603+1skip**.
Novos testes permanentes:
teste 07/08 de modos (servidor), perna de bloqueio por pendência + seis
transições na jornada de modos, negativos de manifesto (04F), prova integrada.
Flakes observados e reexecutados com sucesso: clique de modo fora da viewport
(jornada de modos), visibilidade da seção criativa (jornada de IA), carga do
frontend (boot). Nenhum skip novo mascarado.

## 13. Segurança e configurações

Secret scan do diff: 0 hits. Nenhum segredo impresso/versionado; cofre do
Windows intocado (apenas referência); stores locais preservados; nenhuma
allowlist/preset alterado; nenhuma automação/publicação acionada.

## 14. Revisão e CI

Revisão retrospectiva da PR #68 pelo diff (base..merge): nenhum defeito novo
no código integrado além do item de planejamento pendente (Checkpoint E),
corrigido aqui. Codex: cota de revisões esgotada na PR #68 (sem findings) —
compensação por revisão integral local registrada; na PR desta missão,
tentar novamente e registrar o resultado real.

## 15. Documentação

Este relatório + matriz de aceite + guia operacional atualizado em
`guia-painel-video-studio.md` (§ Operação diária) + contexto canônico
(ESTADO/HANDOFF/PRÓXIMOS/FINALIZAÇÃO). Histórico de falhas preservado.

## 16. Como utilizar o sistema agora

Ver §10 do guia (`docs/guia-painel-video-studio.md`): iniciar/check →
criar trabalho → escolher modo (ou trocar depois pela barra) → briefing →
Criativo IA/guiado/avançado → salvar (drafts **e** planejamento) → validar →
Fila de Produção → conferir `deliveries/` do trabalho (MP4 + TXT + manifesto;
ffprobe 1v/0a). Comandos comprovados: `python tools/video_studio.py --check --json`,
`python tools/workspace_doctor.py --check --json`,
`python tools/run_tests.py --smoke --json`.

## 17. Pendências restantes

- **Comercial/decisão do titular:** autorizar `frame.md` do tenant
  Multitrack Hub (destrava HyperFrames na segunda marca); campanha
  HF-FIRST-06 (aprovação comercial).
- **Autorizações:** nova tentativa de regeneração real só com nova
  autorização (saldo de 2 chamadas não se transfere automaticamente).
- **Ambientais:** Firefox/WebKit/dispositivo físico; duas sessões de navegador.
- **Deliberadas:** sem undo global, sem drag-and-drop, sem geometria livre,
  sem montagem final automática entre modos além da barra de troca.

## 18. Pareceres

- Funcionalidade: **GO COM RESSALVAS**
- Experiência do usuário: **GO COM RESSALVAS**
- Criativo IA: **GO COM RESSALVAS** (real aprovada na cópia; aceite no original NOT RUN por desenho; desvio de processo registrado)
- Integridade: **GO**
- Persistência: **GO**
- Isolamento: **GO**
- Segurança: **GO COM RESSALVAS** (processo de orçamento de chamadas)
- Audiovisual: **GO COM RESSALVAS** (R1 integral PASS; R2 HyperFrames BLOCKED por contrato do tenant)
- Navegador: **GO COM RESSALVAS** (Chromium; demais ambientes NOT RUN)
- Integração Git: **GO COM RESSALVAS** (cota do revisor)
- Prontidão operacional: **GO COM RESSALVAS**
- Prontidão para HF-FIRST-06: **GO COM RESSALVAS** (condicionada às decisões comerciais e ao `frame.md` do Multitrack, se a campanha for nas duas marcas)

## 19. Próxima missão (proposta, não executada)

HF-FIRST-06 — primeira campanha: (1) titular aprova marca/tema/verba;
(2) se Multitrack entrar, authorizar `frame.md` do tenant em missão própria;
(3) produzir com o fluxo homologado (guiado→IA→avançado→fila) usando a
referência de qualidade do Postiz; (4) revisão humana da entrega antes de
qualquer publicação (publicação continua fora do escopo automático).
