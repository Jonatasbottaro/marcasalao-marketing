# QODER-04 — Quality Agent: contrato, gates e elegibilidade

> **Arquivo permanente candidato** (QODER-05, §28). Destino: `docs/planejamento/QODER-04-QUALITY.md`.
> **Não commitado.** Consolidado a partir de `.workspace/logs/qoder-quality/` (16 documentos +
> `09-FINDINGS.json`), que hoje existem **só nesta estação** **[medido: `git ls-files .workspace/logs`
> = 0]** — este arquivo existe para que a auditoria sobreviva à máquina, não para repeti-la.

## 1. Mandato

A QODER-04 **avalia**, não executa. Direitos: ler snapshot imutável, rodar testes, registrar
achados. Proibições: editar o código auditado, marcar gate como atendido por relatório, aplicar
correção sem autorização, tocar allowlist, publicar **[§5 da missão + `03-CONTRATO-SUPERVISOR-EXECUTOR.md`]**.
Base do contrato supervisor × executor: o ambiente agendado **não expõe `qoder_cron`**, então o
executor não pode provar estado do agendador nem se autodesativar **[medido]**.

## 2. Gates QODER-04 (G01–G17) — estado consolidado

Medidos em 07/12 20:50–20:56Z **[medido: `15-GATES-G01-G17.md`]**: **17/17 atendidos**, 15 sem
ressalva, 2 com ressalva (G08 comprovação operacional, G14 próxima tarefa elegível). Não confundir
com os gates **G01–G25 da QODER-05**, que são outra numeração e estão no relatório final desta
missão.

| gate | o que exige | atualização medida em 21:45Z |
| --- | --- | --- |
| G01 | job antigo comprovadamente desativado | **confirmado**: `enabled: false`, `pauseReason: manual`, `nextRunAt: null` **[medido]** |
| G02 | ausência de concorrência impeditiva | **mudou**: havia **trava viva** às 21:42:48Z (`LOCKROOT .workspace/tmp/qoder02`) — o gate agora só se mede no root certo **[medido, Q05-F17]** |
| G03 | mecanismo íntegro | `qf.py` inalterado (sha `6f06639a…`) **[medido]**; continua não versionado |
| G04 | backlog válido | 43 itens `VALID`, 0 novos/0 perdidos após o tick **[medido: diff]** |
| G05 | `domain-check` corrigido | mantido; **novo desvio ao lado**: `gate-check` devolve `CLEAR`/exit 0 com atestação inválida **[medido: CTX-05/16 → Q05-F07]** |
| G08 | comprovação operacional válida | atestação **renovada** 21:11:58Z, vence 2026-12-08T21:11:58Z **[medido]** |
| G14 | próxima tarefa elegível | `Q03 — N.4 fluxo operacional pelo Studio` — **agora em `running`** pela sessão `aa931d3f…` **[medido 21:42:35Z]** |
| G17 | expiração/período experimental preservados | `expiresAt 2026-12-14T17:40:03Z` inalterado; janela de 3 execuções: **3ª em curso** **[medido]** |

## 3. Elegibilidade da QODER-04 (G22 da QODER-05)

**GO PARCIAL — ainda inelegível para ativação.** Fatos **[medido 21:45Z]**:

| condição | estado |
| --- | --- |
| gates G01–G17 (design) | 17/17 atendidos |
| três execuções reais limpas da QODER-03 | exec1 `BLOCKED` (19:44Z, sem atestação na época), exec2 `PROGRESSED` (20:45Z), **exec3 em curso (21:42Z)** ⇒ no máximo 2 limpas, e a 3ª ainda sem resultado |
| achados corrigidos em código | **0 de 14** (`correcoesAplicadas: 0`) |
| provas no workflow de CI | **não** — as 3 provas continuam fora (Q04-F11) e colidem de porta com a suíte existente |
| job QODER-04 criado | **não** (proibido nesta missão) |
| ambiente agendado com `qoder_cron` | **não** (Q04-F09 P1) |

**Não declarar sucesso global com base apenas em relatórios produzidos** **[§28]**: a QODER-04
continua uma especificação aprovada, não uma automação operando.

## 4. Registry de achados

Fonte canônica: `.workspace/logs/qoder-quality/09-FINDINGS.json` — 14 itens com `findingId`,
`severity`, `gitBase`, `evidence`, `reproduction`, `expected`, `observed`, `suggestedFix`,
`acceptanceCriteria`, `requiredTests`, `neededAuthorization` **[medido: campos do arquivo]**.
Preservados sem renumeração pela QODER-05 **[doc 12 §1]**.

Distribuição: P1 ×1 (F09), P2 ×8, P3 ×5. Nenhum P0.

Ao versionar (plano da QODER-05 doc 08 §2), migrar **o JSON**, não uma cópia em prosa: a prosa já
diverge dos números **[medido: Q05-F10 — contagens de teste em 6 documentos]**.

## 5. Colisões de numeração que confundem agentes

| sigla | dono | risco |
| --- | --- | --- |
| `G01…G17` | QODER-04 (auditáveis acima) | um agente que citar "G05 atendido" pode querer dizer o gate de **trava legada** da QODER-05 |
| `G01…G25` | QODER-05 (relatório final) | idem |
| `A-01…A-15` | achados de produto da R4.2 (worktree) | F11: esses docs **não existem na main** **[medido]** |
| `T-041…T-067` | itens TaskFlow (ledger local) | não portável entre estações **[medido: ledger local]** |
| `Q03/Q04/Q05-Fxx` | findings por missão | prefixo `Q04-` escolhido justamente para evitar colisão **[medido: política do JSON]** |

**Regra proposta:** sempre qualificar o espaço de IDs ao citar (ex.: "QODER-04 G05", "QODER-05 G05").

## 6. O que a QODER-06 precisa decidir sobre a QODER-04

1. Criar o job recorrente (preparado em `12-CONFIGURACAO-QODER04.md` +
   `13-PROMPT-RECORRENTE-QODER04.md`) ou manter avaliação por sessão interativa **[declarado: a
   segunda opção é mais barata enquanto só há 2 execuções limpas]**.
2. Se criar: resolver antes F09/Q05-F05 (renovação de atestação) — o Quality Agent agendado tem a
   mesma limitação do Development Agent **[deduzido do contrato do §1]**.
3. Definir o espaço de IDs dos gates para não sobrepor os das missões **[F de doc 12 não cobre; é
   sugestão nova]**.
