# 06 — Homologação do Quality Agent (QODER-04)

QODER-06, etapa N (§18). Fonte recuperada: `.workspace/logs/qoder-quality/12-CONFIGURACAO-QODER04.md`,
`13-PROMPT-RECORRENTE-QODER04.md` (6.956 bytes, sha256 `9f178f59a9926512…`), `10-CONTRATO-DEVELOPMENT-QUALITY.md`,
`15-GATES-G01-G17.md`. Nenhum job foi criado; nenhuma recorrência foi habilitada (§4, G19).

Medição de apoio feita às **03:33Z de 2026-12-08**, com a atestação real no disco:

| comando | resultado | exit |
| --- | --- | --- |
| `lock-status` | `present: false` | 0 |
| `attest-verify --attestation state/CONTROL-PLANE-ATTESTATION.json --old-automation-id 5d018f81-f900-4e98-92f3-77791a119f64` | `VALID`, `validUntilUtc 2026-12-08T21:11:58Z` | 0 |
| `domain-check` **sem** passar atestação/ids | `BLOCKED`, `blockingCount 1`, sinal `job: automação antiga não confirmada como desativada` | **2** |
| `domain-check` **com** atestação + id | `CLEAR`, `blockingCount 0`; a trava órfã `tmp/r42/RUN.lock.orphan-2026-12-07T1111Z.txt` (741,1 min) é `blocking: false` | 0 |
| `gate-check` com atestação | `CLEAR`, `circuit.state CLOSED`, `opens 0`, **`realDeactivation: false`** | 0 |
| `backlog-next` | `NO_ELIGIBLE_WORK` | 2 |

## Gates QA-G01..QA-G12

| gate | verdict | base medida |
| --- | --- | --- |
| QA-G01 três execuções limpas, sem redefinição | **NÃO** | 2 de 5 (exec2, exec3 limpas; exec1 bloqueada por atestação ausente; exec4 com F22/F24; exec5 com divergência registro×mecanismo). Ver `04-BACKLOG-DESTRAVAMENTO.json`. Recusar reinterpretar "limpa" é exigência de §9 |
| QA-G02 nenhuma regressão impeditiva na infraestrutura | **NÃO** | Q05-F22/F24 corrigidos **apenas no candidato**; Q05-F07 reproduzido ao vivo hoje (`domain-check` exit 2 sem plano de controle); 2 achados novos medidos (linhas abaixo) |
| QA-G03 F24 corrigido ou leitura compatível validada | **parcial** | contrato `history@2` validado (42/42, `q06-GREEN.json`), inclusive adaptador de leitura de legado; o driver **ativo** continua `6f06639afd5e…` sem contrato. Não atendido no mecanismo em produção |
| QA-G04 protocolo Development/Quality testado | **parcial** | exclusão mútua e posse testadas (CTX-09/10/11, H-15, H-16); **nenhuma revisão real pela Quality existe**, então o teste de ida e volta (Quality→Development→revalidação) nunca ocorreu |
| QA-G05 auditoria sobre snapshot estável | **atendido em potência** | `1b2cdbe…` estável: zero commits desde 23:45Z [medido]; mas a auditoria de produto (etapa R) ainda não existe, então não há snapshot auditado para revisar |
| QA-G06 ausência de concorrência de escrita | **atendido agora** | `lock-status present:false`; nenhuma execução registrada desde 01:45:06Z |
| QA-G07 permissões restritas | **atendido no papel** | configuração abaixo não amplia nada: sem Full Access, sem alteração de código, sem Git, sem publicação, sem API paga |
| QA-G08 prompt revisado | **pendente** | prompt existe e tem hash, mas a QODER-04 nunca rodou: falta congelar a versão **depois** das correções F22/F24 e da decisão sobre `verifyPresetMediaFiles` |
| QA-G09 existência de entregas novas para revisar | **atendido** | candidato de driver (+366 linhas), suíte (+42 casos), 4 alterações não commitadas na worktree r42, 2 provas fora do CI |
| QA-G10 atestação e supervisão operacionais | **parcial** | atestação válida ~17 h, host-vinculada, escrita por esta sessão; **renovação automática impossível** (Q04-F09 P1) e o driver sem `control-plane.json` cai em BLOCKED sozinho |
| QA-G11 sem dependência obrigatória de ferramenta indisponível | **NÃO — condição decisiva** | `mcp__builtin__qoder_cron` desconectado nesta sessão. Não há como cadastrar, pausar, verificar `enabled` nem consultar o schema efetivo do job. Superfícies alternativas são **produtos diferentes**: `mcp__qca__*` é nuvem (lista vazia) e `mcp__qoder-qmind__*_scheduled_task` exige `notebookId`. §18 manda consultar o schema disponível e não inventar parâmetros |
| QA-G12 teste controlado de execução | **não executável** | §18 autoriza criar o job só para homologar G12, mantendo-o pausado "quando suportado". Sem o agendador, não há como criar nem pausar; §4 proíbe mexer em arquivos internos do aplicativo e §11 proíbe agendamento externo |

## Configuração preparada (não aplicada)

Nome `Marca Salão Marketing — QODER-04 Quality`; run locally; independent task; Auto Approval; **sem**
Full Access; intervalo 4 h; expiração 7 dias a partir da ativação; uma única estação; sem alterar
código do produto; sem commit/push/merge; sem publicação; sem APIs pagas. Contraste com a QODER-03
medido no job `83157160-3b31-4121-8ed6-71270fcf8f30`: `everyMs 7200000` (2 h), `anchorAt
2026-12-07T19:40:03Z`, `expiresAt 2026-12-14T17:40:03Z`, model `efficient`, workspace
`0df45163-cebc-45cc-909b-660e4196bc94` — valores **históricos** da atestação, não consulta de agora.

Função recorrente: recuperar alterações novas → identificar snapshot → revisar evidências → testes
proporcionais e isolados → classificar findings → encaminhar só os autorizados → revalidar → atualizar
auditoria. Sem trabalho novo: `NO_NEW_REVIEW`, encerrar rápido, nunca reauditar o mesmo snapshot.

## Parecer

**Condição impeditiva, não homologado** (G18 aceita expressamente essa saída). Os gates que faltam
não são burocracia: QA-G01 é factual (2 limpas de 5), QA-G03 é de implantação (correção pronta mas não
aplicada ao driver ativo) e QA-G11 é de ambiente (agendador ausente). Ativar agora criaria a segunda
automação recorrente exatamente sobre o mecanismo cuja contabilidade de execuções ainda mente — que é
o problema que a QODER-04 deveria vigiar.

Ordem mínima para reabrir a discussão: (1) decisão do titular sobre N.4/N.5; (2) implantação do
candidato com o prompt da QODER-03 reconciliado ao `history@2`; (3) uma onda de execuções limpas
comprovadas pelo contrato novo; (4) renovação de atestação com `qoder_cron` disponível; (5) só então
QA-G12 em janela supervisionada.
