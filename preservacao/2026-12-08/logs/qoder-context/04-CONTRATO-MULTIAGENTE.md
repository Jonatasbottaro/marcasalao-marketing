# 04 — Contrato multiagente

QODER-05, ETAPA G. Regras que permitem que **sessões, agentes e estações diferentes** trabalhem
sobre o mesmo projeto sem sobrescrever estado nem herdar autorização. Cobre §30 L (Quality
Agent), §30 Q (pareceres separados) e a exigência de parecer independente.

## 1. Papéis e direitos de escrita

| papel | pode ler | pode escrever | não pode |
| --- | --- | --- | --- |
| **Supervisor (titular / sessão interativa autorizada)** | tudo | atestação, decisões, autorização de fase | delegar a máquina o que é decisão de escopo |
| **Driver (tick agendado, QODER-03)** | raiz, `.workspace/logs/qoder-foundation/` | trava, checkpoint, evidência de run, `nextEligible` | commit, push, PR, merge, mudar automação, ampliar permissão |
| **Implementer (sessão de código)** | raiz + sua worktree | worktree própria, testes, evidência da tarefa | tocar a worktree de outro agente; trocar branch do checkout principal |
| **Quality/Auditor (QODER-04)** | snapshot **imutável** do que avalia | achados (findings) | editar o código auditado; vale evidência com `HEAD` registrado |
| **Context (proposto, §16)** | L1/L2, inventário | resumo consolidado, índice | executar tarefas de projeto; ativar sozinho |
| **Subagente de revisão** | o que o prompt entregar | nada (retorna texto) | ver histórico da conversa que originou a revisão |

**[declarado]** — deriva de §5/§31 da missão, das regras do AGENTS.md e do estado observado dos
jobs. Nenhum agente novo foi criado nesta missão; linhas "proposto" são projeto, não fato.

## 2. Isolamento de escrita (regra dura)

1. Uma escrita por artefato de controle. O dono é o `sessionId` dentro de `RUN.lock` de 7 campos;
   sem trava, **não se escreve** estado compartilhado **[medido: incidente das 06:29Z em que T-066
   e T-067 foram abertos sem `RUN.lock`]**.
2. Implementação em worktree exclusiva sob `<RAIZ>/.workspace/worktrees/<tarefa>`; nunca trocar a
   branch do checkout principal enquanto outro agente o usa **[regra do AGENTS.md + 30 worktrees
   ativas]**.
3. Arquivo de sessão alheia é **somente leitura**; editar um `*.jsonl` de transcrição é proibido
   **[política de fases do usuário]**.
4. Snapshot alterado durante auditoria **invalida** o resultado, e não se remenda: re-tirar
   snapshot e re-audar **[medido: comportamento esperado testado em CTX-15]**.
5. Confinamento físico: toda escrita sob `<RAIZ>`; `..`, symlink e junction que escapem são
   recusados **[medido: `inside_any()` usa `os.path.realpath` e resolve junction no Windows;
   CTX-14]**.

## 3. Passagem de estado entre agentes

- **Vocabulário**: os schemas (`state@1`, `backlog@1`, `runlock@2`, `attestation@1`) e os IDs de
  tarefa (BK-xx / T-0xx / Q0x-Fxx). Um agente nunca descreve estado em prosa solta quando existe
  chave própria **[declarado]**.
- **Procedência obrigatória**: todo número citado carrega `[medido]`, `[deduzido]`,
  `[declarado]` ou `[histórico]`, e o artefato que o emitiu. Regra do usuário, incorporada aqui
  **[histórico: memória "Observação vs inferência" + duas ocorrências reais de dedução registrada
  como medição]**.
- **Retorno de subagente é dado, não verdade**: "agente disse sucesso" não fecha gate; conferir
  por `git diff`/arquivo **[política de verificação antes de conclusão]**.
- **Handoff entre sessões**: checkpoint + próximo elegível + trava liberada. Não se presume
  herança de posse: sessões novas **não** anexam ao plano antigo (é exatamente o bloqueio medido
  7× em 07/12) **[medido]**.

## 4. Fallback quando subagente isolado não está disponível

Ordem exigida e testada **[medido: CTX-11]**:

1. tentar o subagente com contexto limpo;
2. se indisponível/negado, **executar sequencialmente na conversa principal** e declarar
   explicitamente que a revisão independente **não** ocorreu;
3. **nunca** preenchter o resultado esperado — ausência de prova vira `NAO_COMPROVADO` no
   relatório, não "passou".

Isso vale também para a revisão Goldfish do EGM (AGENTS.md exige subagente isolado; se o harness
não garante, interromper e reportar).

## 5. Orçamento de atenção

Sem contrato, a delegação é economicamente cega. Proposta (ainda não imposta a agentes existentes,
pois isso seria ampliar política sem autorização **[decisão do §5]**):

| grandeza | limite proposto | justificativa medida |
| --- | --- | --- |
| tokens por subagente de auditoria | ≤ 300k, com relatório em `< 4k` | 751k / 922k / **1.885.509** observados em três delegações **[medido]** |
| subagentes por missão | 2 paralelos, 3 sequenciais | três invocações cobriram arquitetura, testes e docs; mais que isso duplicou leitura **[deduzido dos relatórios]** |
| reuso de resultado | proibido re-executar a mesma auditoria na mesma HEAD | 30 dos 47 casos da `synthetic_tests.py` são idempotência **[medido: 18/18 em duas execuções sobrepostas]** |

## 6. Conflito entre agentes: resolução

- **Conteúdo** → Git (revisar, reconciliar, integrar), nunca realocar pastas **[regra do
  AGENTS.md]**.
- **Posse de plano** → `taskflow_pause` **pela conversa dona**, depois `start`; reiniciar o MCP não
  destrava **[medido: análise do bundle do plugin em 07/12]**.
- **Decisão de escopo** → interromper e perguntar ao titular **[regra do §5]**.
- **Divergência de `revision` entre painel e disco** → o disco (array `events`) é a autoridade; o
  painel é cache **[medido: 144 vs 145/146]**.

## 7. Gate de compatibilidade QODER-04 com este contrato

**[medido + histórico]** A QODER-04 está **elegível em design, inativa na estação**: 17/17 gates
G01–G17 aprovados na auditoria de 07/12; porém o job não foi criado (§5 proíbe), o ambiente
agendado não tem `qoder_cron` (Q04-F09 P1), e a meta de "três execuções limpas" não foi atingida.
Nenhuma das 14 findings Q04-Fxx foi corrigida em código. O contrato acima não muda esse estado;
só define quem poderia mudar o quê.

## 8. G12 (regras multiagente documentadas) — parecer

**GO**: regras de papel, isolamento, fallback e procedimento de conflito estão escritas e, nas
partes que são comportamento de máquina, ancoradas em teste (CTX-04, CTX-05, CTX-09, CTX-11,
CTX-14, CTX-15). **Ressalva**: os direitos de escrita dos papéis são **política proposta**, não
mecanismo aplicado — nada no driver impede uma sessão de escrever fora da trava; a única barreira
é o `guard` e a disciplina.
