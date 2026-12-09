# 12 — Configuração proposta da QODER-04 Quality (NÃO ATIVADA)

Preparação da Etapa U. **Nenhum job foi criado, editado, habilitado ou agendado.** Este
documento descreve a configuração que deverá ser usada **se e quando** o titular autorizar a
ativação, e lista as pré-condições que ainda não foram atendidas.

## 1. Parâmetros propostos

| Campo | Valor |
| --- | --- |
| Nome | `Marca Salão Marketing — QODER-04 Quality` |
| Execução | local (`Run locally`) |
| Tipo | Independent task |
| Aprovação | Auto Approval |
| Full Access | **não** |
| Frequência | 4 horas |
| Defasagem | preferencialmente defasada em relação ao Development Agent (QODER-03, 2 h) |
| Período experimental | 7 dias, contados **após** futura autorização |
| Publicação automática | não |
| Alteração do código do produto | não |
| Commit / push | não |
| Workspace | o mesmo `workspaceId` da QODER-03 (`0df45163-cebc-45cc-909b-660e4196bc94`) |
| Modelo | a decidir pelo titular; a QODER-03 usa `efficient` |
| Prompt | `13-PROMPT-RECORRENTE-QODER04.md` |

A defasagem de horário é conveniência de leitura, **não** mecanismo de exclusão mútua. A
exclusão mútua continua sendo a trava de sete campos em `RUN.lock`, que a Quality não adquire.

## 2. Pré-condições de ativação

| # | Pré-condição | Estado |
| --- | --- | --- |
| 1 | Pelo menos **três execuções reais limpas** da QODER-03 | **não atendida** — há uma execução supervisionada em andamento nesta missão |
| 2 | Aprovação específica do titular para a segunda automação recorrente | **não concedida** |
| 3 | Gates G01–G17 avaliados e com parecer | em avaliação nesta missão (Etapa S) |
| 4 | Runbook de renovação de atestação definido (Q04-F09) | **não definido** |
| 5 | Prompt recorrente revisado e congelado com SHA-256 | atendido para a QODER-03; pendente para a QODER-04 |
| 6 | Nenhum bloqueio aberto | atendido no instante desta missão |

A missão §26 proíbe ativar a segunda automação recorrente antes de comprovar três execuções
reais limpas da QODER-03 **e** obter aprovação específica. Nenhuma das duas condições foi
satisfeita.

## 3. O que a QODER-04 não deve ter

- **Sem** `qoder_cron` como dependência de entrada: o ambiente agendado não expõe essa
  ferramenta (medido). A leitura do estado das automações, quando necessária, vem da atestação
  do supervisor, com validade curta e revogável.
- **Sem** escrita em `BACKLOG.json`, `CURRENT-STATE.json`, `RUN-HISTORY.jsonl`, `BLOCKERS.json`.
- **Sem** aquisição de `RUN.lock`.
- **Sem** emissão, renovação ou revogação de atestação.
- **Sem** Full Access, sem alteração de `AGENTS.md`, sem alteração de guardrails ou allowlists,
  sem alteração de workflows de CI.
- **Sem** render real dependente do titular, sem publicação, sem consumo de API paga.
- **Sem** commit, push, PR, merge ou deploy.

## 4. Ciclo de vida previsto

1. Preparação (esta missão): configuração e prompt documentados, nada ativado.
2. Autorização do titular: criação do job com os parâmetros acima.
3. Período experimental de 7 dias: cada execução produz relatório; qualquer bloqueio impeditivo
   suspende logicamente o job.
4. Encerramento do período: revisão dos relatórios; o titular decide manter, ajustar ou
   desativar. **Não** há extensão automática de expiração.

## 5. Estado desta preparação

| Item | Estado |
| --- | --- |
| Job criado | não |
| Job editado | não |
| Job habilitado | não |
| Agendamento definido no sistema | não |
| Prompt redigido | sim, em `13-PROMPT-RECORRENTE-QODER04.md` |
| SHA-256 do prompt redigido | `9f178f59a9926512495e2aadd456f07a06da897fdb3262eac82c072d48f9261a` (6956 bytes, 148 linhas) |
| Autorização de ativação | não |

O hash é detecção de corrupção do arquivo, não assinatura nem prova de autorização. Se o texto
for revisado, o hash muda e o novo valor deve ser registrado aqui.
