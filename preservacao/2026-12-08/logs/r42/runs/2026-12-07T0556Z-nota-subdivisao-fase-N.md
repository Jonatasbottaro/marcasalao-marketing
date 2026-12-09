# Nota de vigia — a fila da Fase N foi subdividida (07/12 05:52Z)

Observação somente-leitura. O monitor desta estação viu o mesmo run (`sess=62da5fb5…`,
`runId=48e75acd…`, adquirido às 05:34:55.232Z) mudar o `taskId` da trava de **T-054** (05:37:46Z) para
**T-063** (05:52:49Z). Conferi na ledger: o plano passou de 62 para **65** itens.

| Item | Título | `parentId` | Estado |
| --- | --- | --- | --- |
| T-054 | R4.2 — Fase N: homologação da reutilização | — | `running` (pai continua aberto) |
| T-063 | R4.2 — Fase N.1-N.3: duas instâncias do mesmo preset | `T-054` | `running` (sessão `62da5fb5…`) |
| T-064 | R4.2 — Fase N.4: fluxo operacional pelo Studio | `T-054` | `pending` |
| T-065 | R4.2 — Fase N.5: testes negativos de campo | `T-054` | `pending` |

**Não é desvio de escopo.** `docs/planejamento/R42-DRIVER.md:192` autoriza explicitamente: "Uma fase por
run. Se a fase exigir mais de um contexto, subdividir com `taskflow_add` (`parentId` do item da fase) e
concluir o pai só quando os filhos terminarem." Os três filhos usam o prefixo `R4.2 —`, têm
`independent: false` e `mode: inline`, e **nenhum plano novo foi criado** — o `taskflow_plan` proibido pelo
contrato (§linha 24, liberado apenas para re-semeadura com autorização do titular) continua sem uso. A
frase do log da M ("nada foi subdividido") valia para a M, não como regra permanente.

Consequências práticas para a vigia, registradas para não confundir um próximo passe:

1. **Dois itens `running` simultâneos são esperados** (pai + filho) e **não** configuram colisão de posse:
   a trava tem dono único (`runId` igual nos dois instantes) e nenhum outro item da fila está reivindicado.
2. **O critério de fechamento da Fase N mudou**: não é mais "`T-054` completou", e sim T-063 → T-064 → T-065
   (`dependsOn` `[T-063]` nos dois últimos) e só então o pai `T-054`. O parecer consolidado que eu devia ao
   fim da M já foi entregue (`2026-12-07T0545Z-relatorio-consolidado-A-M.md`); o fechamento da N passa a ser
   por sub-itens.
3. **Evidência da N já em produção**: `2026-12-07T0555Z-T-063-N-reuse-proof.txt` apareceu em
   `<RAIZ>/.workspace/logs/r42/runs/` — caminho absoluto, como o run passou a usar depois do desvio de
   `$OLDPWD` corrigido na M.
4. **Heartbeat da N saudável** até aqui: `heartbeatUtc=05:52:35.950Z` → 0,4 min na medição desta estação,
   dentro do teto de 10 min do contrato (diferente de J, K e M).
5. N é fase de homologação com **render real**: fica pendente conferir o teto de 90 min da banda de render e
   o estado do Chrome nesta estação (hipótese de trabalho que a R4 ainda não derrubou), além de o item 0 e o
   R-1 continuarem abertos — a N deve ser a primeira fase a medir hash de projeto **derivado**, se
   materializar valores.

Troca de monitor: criei `.workspace/tmp/r42/watch/n-state.mjs` (assinatura só com estado: dono da trava +
status de T-054/T-063/T-064/T-065 + HEAD) e iniciei o monitor `b2jd6vwxc`. O monitor antigo (`b3wggzjy8`,
que vigiava T-051/T-052) **não pôde ser encerrado**: `TaskStop` falhou duas vezes com
"Windows Bash leader exited before ownership could be confirmed". Ele é somente-leitura e apenas imprime ao
mudar, então convive sem efeito colateral; registro o limite em vez de matar processo por fora.

---

- Host: Escritorio · `<RAIZ>` = `C:/Users/Usuario/Documents/GitHub/marcasalao-marketing`.
- Sessão desta nota: `6dc80e5d-2e38-8666-bdf1-fe3a54abf888` (vigia somente-leitura; nada reivindicado,
  nenhuma escrita de outra sessão desfeita, Git sempre com `--no-optional-locks`).
- **Nenhum arquivo ou diretório relacionado ao projeto foi criado ou mantido fora de
  `C:/Users/Usuario/Documents/GitHub/marcasalao-marketing`.**

## Adendo 06:14Z — colisão de porta na prova nova da N (verificado, ainda em curso)

A `tools/ci_studio_preset_reuse_proof.py` da N declara `--port` default **8808** (`:263`), e essa porta já
pertence a `ci_studio_video_api_proof.py` (`.github/workflows/local-render-validation.yml:751`). É o mesmo
tipo de choque que a K teve com a 8807 (`:747`, `ci_studio_connections_proof.py`), com a diferença de que
aqui a colisão está no **default do script**, não numa escolha manual do run.

Portas default das provas fora do CI, conferidas uma a uma: `ci_studio_presets_proof.py` 8806 (`:122`),
`ci_studio_preset_reopen_proof.py` 8818 (`:78`), `ci_studio_preset_reopen_ui_proof.py` 8819 (`:352`),
`ci_hyperframes_concurrency_proof.py` 8815 (`:102`), `ci_hyperframes_queue_proof.py` 8813 (`:55`) — todas
livres, porque o workflow só ocupa 8127, 8796–8799, 8803, 8804, 8807, 8808 e 8810. Basta, portanto, mover a
reuse para **8811+** (ex.: 8817) quando ela for plugada.

Contagem do gap: o repositório tem **15** `tools/ci_*_proof.py` e o workflow elenca **9**. As 6 ausentes são
`ci_hyperframes_concurrency_proof`, `ci_hyperframes_queue_proof`, `ci_studio_presets_proof`,
`ci_studio_preset_reopen_proof`, `ci_studio_preset_reopen_ui_proof` e `ci_studio_preset_reuse_proof` — ou
seja, **toda** a superfície de presets da R4.2 (K, L e N) existe como prova versionada que nunca roda em CI.
