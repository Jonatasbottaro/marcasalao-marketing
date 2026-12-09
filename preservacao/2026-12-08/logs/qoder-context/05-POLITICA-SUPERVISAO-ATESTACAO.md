# 05 — Política de supervisão e renovação de atestação

QODER-05, ETAPAS E + §30 C. Substitui a prática implícita ("renovo quando lembro") por
procedimento verificável. Nome fixo exigido pelo §28; nenhum outro documento do projeto trata
disto hoje **[medido: `grep -rl ATTESTACAO docs/` sem resultado]**.

## 1. O que a atestação prova — e o que ela não prova

**[medido]** `qf.py attest-write` grava em `<raiz>/CONTROL-PLANE-ATTESTATION.json`
(schema `qoder-foundation/attestation@1`) a observação de **duas condições locais**: o job antigo
está desativado e o job novo existe/está ativo, lidas pelo `qoder_cron` da sessão. Ela **não**
prova que a automação cumpriu tarefa, que houve progresso ou que o ambiente agendado tem as
ferramentas de que precisa.

Limitação estrutural vigente, reiterada: **ambiente agendado não expõe `qoder_cron`** **[medido
no run QODER-03 de 07/12]**. Portanto o supervisor humano (ou a sessão interativa) é o único
emissor possível; o driver pode *consumir* atestação, nunca *emiti-la* por conta própria.
Consequência: o teto de 24 h (`ATTESTATION_MAX_HOURS = 24` **[medido]**) é um contrato
assimétrico — exige renovação por uma parte que não roda no tick.

## 2. Validade e expiração

| campo | regra | origem |
| --- | --- | --- |
| `observedAtUtc` | instante da observação real | **[medido: 2026-12-07T21:11:58.189Z]** |
| validade | 24 h a partir da observação | **[medido: expira 2026-12-08T21:11:58Z]** |
| `host` | `socket.gethostname() \| caminho` | **[medido: `host_tag()`]** |
| verificação | `attest-verify` ⇒ `VALID`; `domain-check` ⇒ bloqueio com `attestationProblems` quando inválida ou de outra estação | **[medido: CTX-05]** |

**Achado de severidade P2 [medido]:** `gate-check` devolve `CLEAR` e código de saída 0 mesmo com
atestação ausente ou expirada; quem recusa é `domain-check` (saída 2). A política passa a exigir
`domain-check` como gate de atestação; deixar `gate-check` sozinho **não** é sinal de saúde.
Não alterei a semântica do mecanismo ativo — só documentei e testei a diferença.

## 3. Procedimento de renovação (executor: sessão interativa autorizada)

1. Ler o estado vivo do agendador: `qoder_cron` → `list` (job antigo `5d018f81…` **disabled**,
   QODER-03 `83157160…` **active**). **[medido nesta sessão]**
2. Confirmar que nenhuma execução concorrente segura a trava (`lock-status` sem dono ativo, ou
   dono `cold`). **[medido 21:31Z: sem trava]**
3. `attest-write` com os dois IDs do plano de controle da estação; o driver grava arquivo +
   revogação sidecar. **[medido]**
4. Imediatamente `attest-verify` e `domain-check`, registrando as saídas em
   `.workspace/logs/qoder-context/evidencias/`. **[medido: `VALID` / bloqueio residual do sinal
   de job não relacionado]**
5. **Nunca** copiar o JSON de outra estação para "resolver" expiração. Isso é falsificação de
   supervisão, não renovação (ver 03, seção 2).

## 4. Alternativas quando a renovação é impossível

| alternativa | efeito | risco |
| --- | --- | --- |
| janela maior que 24 h | elimina a corrida relógio-tick | perde o ponto forte da política (reprovar estado velho); exige decisão do titular |
| renovação manual diária pelo supervisor | mantém semântica | falha humana; depende de estação acordada |
| classificação `prevista` no breaker (patch P4 do candidato) | expiração conhecida **não** abre o circuito, apenas registra `plannedExpiry` e recusa fail-closed **[medido: suíte, caso CTX-16]** | precisa que o titular aceite que expiração programada é evento esperado |
| atestação multiestação (lista de hosts autorizados) | permite renovar de qualquer máquina aprovada | hoje a verificação é monotarefa por host **[medido]**; ampliação = decisão do titular |

## 5. Riscos residuais declarados

- **R-1**: se o titular não renovar em 24 h, o tick passa a recusar **serviço útil**, não apenas
  escrever no repositório — a fila inteira congela. Evidência: 4+ bloqueios consecutivos de
  continuidade registrados em 07/12 por posse de plano, não por atestação **[histórico]**.
- **R-2**: atestação válida na estação A não garante que a estação B tem as mesmas automações.
  O `host` no arquivo é defesa parcial, não prova de equivalência **[declarado]**.
- **R-3**: `RUN.lock` sem dono vivo sem *watchdog* significa que uma sessão pode morrer segurando
  o plano; a recuperação hoje é manual e exige `taskflow_pause` pela conversa dona **[histórico:
  análise do bundle do plugin]**.

## 6. Procedimento manual de emergência (titular)

Sem o driver: (a) conferir `qoder_cron`; (b) conferir se existe `RUN.lock` e quem é o dono;
(c) se o dono estiver morto, remover **somente** a trava e registrar o motivo em
`BLOCKERS`/log; (d) nunca editar o ledger interno do Qoder — ação proibida pela missão §5.

## 7. Estado da meta "expiração resolvida"

**GO PARCIAL.** A renovação funciona e foi executada nesta missão (E.2 completo: escrita,
verificação `VALID`, bloqueio de outra estação provado por CTX-05). A **causa estrutural** —
ambiente agendado sem ferramenta de observação — permanece; nenhuma alternativa acima foi ativada
porque todas exigem decisão do titular. Registro como Q05-F05.
