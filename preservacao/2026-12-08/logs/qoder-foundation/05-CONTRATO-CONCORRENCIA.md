# ETAPA G — Contrato de concorrência (trava de 7 campos)

Implementação: `continuity/qf.py` subcomandos `lock-status`, `lock-acquire`, `lock-heartbeat`,
`lock-release`, `domain-check`. Prova: T01–T07, T15 **[medido]**. Fonte normativa do formato:
`docs/planejamento/R42-DRIVER.md` l.126–194 (worktree `.workspace/worktrees/r42`).

## 1. Auditoria da trava antiga

| Aspecto | Domínio antigo (R4.2 / job `5d018f81`) | Novo domínio (QODER-03) |
| --- | --- | --- |
| Caminho | `.workspace/tmp/r42/RUN.lock` | `.workspace/tmp/qoder02/RUN.lock` *(proposto)*; instância de fundação em `.workspace/logs/qoder-foundation/state/RUN.lock` |
| Formato | chave `=` ou `:` , 7 campos | chave `:` , mesmos 7 campos |
| Campos reais lidos no resíduo | `sessionId=786555bd…`, `runId` , `taskId=(none yet)`, `attemptId`, `startedUtc`, `heartbeatUtc`, `host="ESCRITORIO | C:/Users/…"` | parser aceita **os dois separadores** **[medido — T15]** |
| Aquisição | **sobrescrever** (instrução literal do prompt do job) | `os.O_CREAT\|os.O_EXCL` exclusiva |
| Posse | sessionId | par `(sessionId, runId)` revalidado por releitura |
| Reivindicação de órfã | "idade > 90 min ⇒ reivindique" | idade é **necessária, não suficiente**; exige 4 corroborações |
| Estado medido hoje | ausente; resíduo preservado não bloqueante (98,6 min) | trava ativa desta missão, `contractProblems: []` **[medido]** |

Caminho novo **não** elimina concorrência com o domínio antigo — por isso existe `domain-check`, que
varre `OLD_LOCKS` (o `.lock` vivo do r42 **e** o resíduo órfão preservado) e só libera quando nenhum
sinal de concorrência real permanece. **[medido]**: `domain-check --old-job-disabled` → `CLEAR`,
`blockingCount 0`, com o resíduo listado como não bloqueante. Sinais que bloqueiam: trava viva do
domínio antigo, job antigo habilitado, porta do Studio em escuta **[medido em T15: porta em escuta ⇒
`BLOCKED`]**.

## 2. Por que não `flock`/`msvcrt.locking`

Cada chamada de ferramenta do Qoder é um processo próprio; **nenhum processo atravessa um tick
agendado**. Locks consultivos de SO são liberados na primeira saída de processo e passariam a
reportar "livre" enquanto outro run está vivo — sinal falso, pior que não ter trava. **[deduzido, e
consistente com T02/T04: a exclusão vem do sistema de arquivos, não do processo]**. A exclusão correta
é, portanto, **criação exclusiva de arquivo com conteúdo identificador**, que é atômica em NTFS e em
POSIX locais.

## 3. Corridas examinadas e resultado

| Corrida | Como foi testada | Resultado |
| --- | --- | --- |
| Dois runs sequenciais distintos | `acquire A`, `acquire B` | `ACQUIRED` / `HELD_BY_OTHER` **[T04]** |
| 8 processos simultâneos no mesmo alvo | `Popen` × 8, mesmo sandbox | **exatamente 1 vencedor**, 7 recusados, rcs ≠ 0 **[T04, medido]** |
| Escrita simples que sobrescreve | recusada pelo protocolo (só `O_EXCL`) | nenhuma aquisição sem exclusividade **[T01–T04]** |
| Heartbeat de não-dono | `lock-heartbeat` com runId alheio | `REFUSED`, arquivo intacto **[T05]** |
| Liberação de não-dono | `lock-release` de outro runId | `REFUSED`, trava permanece; liberação legítima confirmada por `exists` **[T06]** |
| Reivindicação de trava órfã | 240 min + subconjuntos de corroborações | idade sozinha ⇒ recusa; 1 de 4 ⇒ recusa com o nome da falta; todas ⇒ `CLAIMED` **preservando** a trava anterior como `RUN.lock.orphan-<stamp>.<oldRunId>` **[T07]** |
| Reivindicação de órfã em corrida | ticket exclusivo `<lock>.claim.<runId>` | dois reivindicadores concorrentes não produzem dois donos **[T07/T15, medido no formato real]** |
| Identidade diferente entre runs | run novo retomando estado do disco | `ACQUIRED` sem herdar posse anterior **[T03 — cumpre D03]** |

### 3.1 As 4 corroborações de abandono

`claim_eval()` exige, além de `idade > max_age` (padrão 90 min):

| Chave | Asserção | Quem sabe |
| --- | --- | --- |
| `c0_idade_acima_de_max_age` | heartbeat mais velho que o teto | o módulo (lê o arquivo) |
| `c1_heartbeat_parado_por_3_intervalos` | parado por ≥ 3× o intervalo (10 min) | o módulo |
| `c2_nenhum_item_running_desse_owner` | nenhum item `running` daquele dono | **o agente informa** (conhece a fila) |
| `c3_nenhuma_sessao_ativa_do_dono` | nenhuma sessão ativa daquele dono | **o agente informa** (conhece o harness) |
| `c4_host_coincide` | o `host` da trava é esta máquina | o módulo compara com o `--host` informado |

O módulo **recusa** quando qualquer corroboração informada está ausente — é o guard-rail verificável
**(T07 [medido])**. "Idade nunca é, sozinha, prova de abandono" é a regra canônica, não uma
recomendação.

## 4. Limitações residuais (registradas, não resolvidas)

1. **Escopo = um sistema de arquivos local.** A exclusividade vale dentro de uma estação. Duas
   estaçãoes rodando a mesma automação sobre cópias independentes **não se veem**. O alinhamento é por
   Git, não por lock.
2. **Repositório sincronizado por nuvem** (OneDrive/Dropbox sobre `<RAIZ>`) pode materializar os dois
   lados tarde demais e anular a exclusividade. A regra de portabilidade do `AGENTS.md` já proíbe
   sincronizador sobre o checkout — a trava depende disso.
3. **Não há watchdog.** Se um run morre entre adquirir e liberar, a trava fica até as corroborações
   permitirem reivindicá-la. Isso é **desejável** (falha fechada), mas custa um atraso de até ~30 min
   por incidente, já que o heartbeat precisa parar por 3 intervalos.
4. **Agentes fora do protocolo** podem escrever o arquivo na mão. Detecção existe (`contractProblems`),
   prevenção não.
5. **Relógio do host** é a fonte das idades; salto de fuso/NTP pode adiantar ou atrasar a leitura de
   idade. Mitigação parcial: `c1` exige 3 intervalos, não 1. **[deduzido]**

## 5. Veredito exigido pela missão

> "Se o protocolo não oferecer garantia suficiente de exclusão, registrar a limitação e bloquear a
> ativação recorrente."

Para **uma única estação local**, com o `AGENTS.md` proibindo sincronizador sobre o checkout, a
garantia é suficiente: exclusividade atômica medida em corrida de 8 processos, posse por conteúdo,
recusa de mutação por não-dono e reivindicação de órfã sob 5 condições. **A ativação recorrente fica
liberada com uma condição dura**: a automação deve ser habilitada em **uma só estação** e o
`domain-check` deve retornar `CLEAR` antes de qualquer aquisição. Se a missão mudar para execução em
mais de uma estação, ou se o checkout passar a viver em pasta sincronizada, a limitação §4.1/§4.2
passa a ser impeditiva e a ativação deve ser bloqueada até existir exclusão entre estações. **[deduzido
dos itens medidos]**
