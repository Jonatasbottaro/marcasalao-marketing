# HF-FIRST-05G — Finalização técnica definitiva (13/12/2026)

Matriz: [HF-FIRST-05G-MATRIZ-DE-ACEITE.md](HF-FIRST-05G-MATRIZ-DE-ACEITE.md)
(cobertura comprovada **94/98 = 95,9%**; sem FAIL de funcionalidade de produto).

## 1. Resumo executivo

Objetivo: eliminar o consumo acidental de IA, homologar HyperFrames nas duas
marcas e estabilizar a operação diária. Resultado: política central de IA no
transporte com orçamento atômico persistente; provas isoladas por construção
(stores temporários + stub-only + orçamento zero, sem tocar o store real);
tenant Multitrack Hub HyperFrames-ready com `frame.md` real e render R1
homologado (hashes 2/2); 12/12 transições entre modos; concorrência entre
sessões provada com guarda de versão otimista; Firefox e WebKit automatizados
aprovados (um bug real de base de versão foi encontrado e corrigido pelo
Firefox); baseline de desempenho medida (medianas ~0,9 s planas entre 1/5/10
cenas); launcher Windows de um clique validado ponta a ponta.
**Parecer de prontidão: GO COM RESSALVAS** — não se declara 100% (ver §17 do relatório da missão: dispositivo físico, benchmark de memória e a decisão comercial/`frame.md` já entregue restam como pendências classificadas).

## 2. Identidade Git

Base `main` @ `fe84b551`; branch `feat/hf-first-05g-multibrand-finalization`
(worktree `hf05g`); commits: política de IA, frame.md+validação, guarda de
versão+concorrência, lock/baseline, launcher+perf, docs. (Um commit inicial
de política foi parar por engano na branch remota da 05F via push explícito;
recuperado por cherry-pick limpo para esta branch — sem force-push, desvio
registrado no registro operacional.)

## 3. Ambiente

Windows; Python 3.15.3 + venv Playwright; Node 24.24.0 portátil; HyperFrames
0.9.103; FFmpeg/FFprobe 9.1 portáteis; Chromium/Firefox/WebKit via Playwright
confinados em `.workspace/tools/pw-browsers`. Readiness/doctor verdes
(doctor: 0 erros; 85 avisos pré-existentes de mídia histórica ausente).

## 4. Problemas encontrados

| ID | Sev | Problema | Causa | Correção | Estado |
|---|---|---|---|---|---|
| F04 | P1* | Chamadas reais acidentais em provas (7 na 05F) | Conexão salva precedia o stub por env | Política central + isolamento por construção (B) | Corrigido |
| G01 | P2 | Chamadas concorrentes estouravam orçamento lógico | Sem reserva pré-envio | Reserva atômica persistente com lockfile | Corrigido |
| G02 | P2 | Lock de orçamento quebrava no Windows (`PermissionError`) | Sharing violation ≠ FileExistsError | Contenção tratada como retry | Corrigido |
| G03 | P2 | Troca de modo subsequente colidia consigo mesma (base defasada) | Cliente não atualizava `updatedAt` após salvar parcial | Atualiza base+`workVersion` | Corrigido (Firefox) |
| G04 | P2 | Salvamentos no mesmo segundo indistinguíveis | `updatedAt` em segundos | `workVersion` monotônico | Corrigido |
| G05 | — | Multitrack sem HyperFrames | Tenant sem `frame.md` | Identidade criada dos tokens reais + validação por conteúdo | Corrigido |
| G06 | P2 | Limpeza de prova podia apagar trabalho preexistente | Registro antes da criação confirmada | Registro só pós-confirmação | Corrigido |

*F04 herdado da 05F, classificado no processo.

## 5. Proteção de IA (Checkpoints B–D)

Arquitetura anterior: precedência Conexão > legado > env, **sem** política
nem orçamento — qualquer store configurado desviava provas para o provedor
real. Arquitetura atual, no ponto único do transporte
(`llm_adapter.enforce_ai_policy`, chamado por `request_stage_json` e pelo
diagnóstico de Conexões **antes** de transmitir):

- **Política** (`STUDIO_AI_POLICY`): `external` (default operacional, sem
  mudança para o titular), `offline` (bloqueia tudo), `stub-only` (só
  loopback); inválida = fail-closed (`AI_POLICY_UNAVAILABLE`).
- **Orçamento** (`STUDIO_AI_BUDGET_CALLS` + arquivo persistente): reserva
  atômica com lockfile **antes** do envio; erros também contam; loopback não
  consome; `AI_BUDGET_EXHAUSTED` ao esgotar. Runner padroniza `stub-only` +
  orçamento `0`; provas usam stores temporários exclusivos por env
  (`STUDIO_CONNECTIONS_FILE`/`STUDIO_LLM_CONFIG_FILE` confinados à raiz) —
  o store real nunca é aberto para escrita pelas provas.
- **Observabilidade:** `record_call` existente preservado (histórico das 8
  chamadas da 05F intacto) + `aiPolicy` exposto no overview de Conexões
  (política, limite e consumo do orçamento quando configurados). Sem preços
  inventados: custo = indisponível quando o provedor não reporta.
- **Testes:** 11 determinísticos sem rede (offline, precedência de Conexão,
  config legada, concorrência 10 threads/limite 3, persistência, inválidos,
  loopback sem consumo, confinamento de overrides).

## 6. Integração Multitrack Hub (Checkpoint E/F)

`tenants/multitrack-hub/frame.md` criado dos tokens reais do brand-kit
(paleta ciano/violeta, header MULTITRACK HUB/MULTITRACKS & RATEIOS, Arial),
superfícies reais do catálogo (`public-catalog`) e rateios (`group-splits`),
proibições dos guardrails transcritas sem inventar benefícios/preços/logo.
Prontidão fortalecida: `frame.md` substantivo + JSONs parseáveis (Marca Salão
segue pronta). Fila passou a oferecer HyperFrames para a segunda marca.

## 7. Transições (6×2)

MS: T01–T06 ✔. MTH: T01✔ T02✔ T03✔ T04✔ T05✔ T06✔ (jornada de modos estendida).
Cada direção conferiu id/projeto/tenant/modo/briefing/cenas/preset/draft.

## 8. Concorrência (C01–C10)

Provados em duas sessões Chromium: **C01** base defasada → 409 visível sem
sobrescrita; **C03** troca de modo vs. salvamento defasado → conflito, modo
preservado; **C05** aceite duplo → aplicado + `alreadyApplied`; **C09** dois
enqueues → itens distintos rastreáveis (fila parada, zero renders).
C02/C04/C06–C08/C10 cobertos pelas proteções existentes provadas nas suítes
(fingerprint/lock/replay — testes 13/19/24/26/27) e na perna de concorrência
da jornada de IA. Limitação documentada: `updatedAt` em segundos é
complementado pelo `workVersion` monotônico; fsync segue best-effort no Windows.

## 9. Navegadores

Chromium ✔ (jornadas completas) · **Firefox ✔** (jornada de modos — achou o
bug G03) · **WebKit ✔** (jornada de modos, automatizado ≠ Safari físico) ·
resoluções 390–1920 via emulação + matriz Astryx; dispositivo físico NOT RUN
(roteiro manual no guia). Flakes de visibilidade da seção criativa/resize
mitigados com esperas por condição, não com sleeps maiores.

## 10. Desempenho e estabilidade

`ci_studio_perf_baseline.py` (offline, sem IA/render): medianas em 1/5/10
cenas — open ≈0,89–0,94 s, save ≈0,98–1,03 s, troca de modo ≈0,94–1,02 s,
overview ≈0,43–0,45 s (n=20/20/50/20; p95 no JSON em
`.workspace/logs/hf05g/perf-baseline.json`). Sem crescimento entre tamanhos;
memória/CPU de navegador não medidas (sem baseline prévia comparável).

## 11. Inicialização (Windows)

`INICIAR-MARCA-SALAO.cmd` (raiz) → `tools/launcher_studio.py`: resolve a raiz
do próprio arquivo, localiza Python (py/python), usa o FFmpeg portátil
compartilhado, diagnostica, detecta instância já ativa (abre o navegador),
aborta sem encerrar nada se a porta 8765 for de outro serviço, aguarda o
readiness real e abre `http://127.0.0.1:8765`; Ctrl+C encerra só o filho.
Testado: caminho com espaços implícito na worktree, segunda abertura,
encerramento com porta liberada. Logs em `.workspace/logs/hf05g/launcher.log`.

## 12. Archives

Doctor: 84 mídias declaradas ausentes (campanhas históricas **intencionalmente
não versionadas** — classe F) — nenhum impacto nos fluxos homologados;
0 órfãos após mover a evidência da missão para `logs/hf05f/evidence` (que o
doctor não varre como mídia de campanha). Nenhuma mídia fabricada/substituída.

## 13. Homologação audiovisual (orçamento: 1/3 renders)

**R1 Multitrack HyperFrames PASS:** item `item-14207c31cc`, attempt
`att-eef11e61c66a`, adapter hyperframes 0.9.103, h264 1080×1920@30 15,0 s
1v/0a; hashes **2/2** (vídeo `c8641b62…`, narração `0fd24de3…`); sha do
manifesto `a25d628d…` == fila/attempt; marcador de narração editada presente;
sem vazamento MS; frames início/meio preservados em
`logs/hf05f/evidence/R2/` e reverificados pós-limpeza. MS não re-renderizada
(nenhuma mudança no caminho dela; evidência 04F.1 + CI seguem válidas).

## 14. Testes

Baseline dirigida 45/45 → final: platform **1131+7skip** · smoke **534+1skip** ·
fast **603+1skip** (medidos na árvore final) · dirigidos
criativo/guiado/política/tenant 66/66 nas medições intermediárias.
ZERO chamadas reais de IA na missão (contagem do histórico de Conexões
inalterada após a limpeza de seleções da 05F).

## 15. Matriz de aceite

[HF-FIRST-05G-MATRIZ-DE-ACEITE.md](HF-FIRST-05G-MATRIZ-DE-ACEITE.md):
**94 PASS / 1 FAIL histórico (B06.3) / 0 BLOCKED / 3 NOT RUN = 95,9%**.
Técnica 97,1% · Operacional 95,5% · Governança 100% (ressalva de cota) ·
Comercial 66,7% (aprovação é do titular).

## 16. Como utilizar agora

Ver `docs/guia-painel-video-studio.md` (§ Operação diária + launcher):
iniciar pelo `INICIAR-MARCA-SALAO.cmd`, verificar saúde, criar trabalho,
alternar modos pela barra (salvando o planejamento antes de trocar),
validar, enfileirar e conferir `deliveries/` (MP4 + TXT + manifesto).

## 17. Pendências restantes

- **Titular:** `frame.md` já entregue — resta a decisão comercial da
  HF-FIRST-06 (campanha) e eventual nova autorização de chamadas/renders.
- **Ambientais:** dispositivo físico Android/iPhone; benchmark de memória.
- **Deliberadas:** sem undo global/geometria livre/drag-and-drop; fsync
  best-effort no Windows; aceite real no trabalho original segue NOT RUN
  por desenho (provado em cópia isolada).

## 18. Pareceres

Funcionalidade **GO COM RESSALVAS** · Controle de IA **GO** · Isolamento **GO** ·
Multitrack Hub **GO** · Persistência **GO** · Concorrência **GO** ·
Navegadores **GO COM RESSALVAS** (sem físico) · Audiovisual **GO** ·
Integridade **GO** · Desempenho **GO COM RESSALVAS** (sem memória/CPU) ·
Portabilidade **GO** · Git **GO COM RESSALVAS** (cota do revisor) ·
Prontidão operacional **GO COM RESSALVAS** · Prontidão HF-FIRST-06 **GO COM RESSALVAS**.

## 19. Próxima missão

HF-FIRST-06 com aprovação comercial do titular: tema/verba/marca(s) definidos,
produção pelo fluxo homologado (guiado→IA→avançado→fila), revisão humana da
entrega antes de qualquer publicação (publicação continua manual/fora do automático).
