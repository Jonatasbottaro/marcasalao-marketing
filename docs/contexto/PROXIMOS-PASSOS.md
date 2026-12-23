# Próximos passos

**Base verificada (AUD-02.1/AUD-02.2/AUD-02.3, 23/12/2026):** `main` e `origin/main` @
`4c009a6401d2603ef3c2b832949571db3e004ac6` (merge da **PR #82** — entrega documental
AUD-01/AUD-01.1/AUD-01.4; inclui PR #83 — contratos/integridade de presets, `4524f98a`; PR
#80 — HF-FIRST-06F, 21/12/2026; PR #79 mesclada antes em `dadd54cc…`). O ciclo documental
AUD-01 está encerrado e as auditorias AUD-02.1/AUD-02.2/AUD-02.3 foram concluídas; conferir
sempre a ponta real no Git.
**Este arquivo contém só a fila vigente**; o histórico das rodadas anteriores foi preservado
em [PROXIMOS-PASSOS-HISTORICO.md](PROXIMOS-PASSOS-HISTORICO.md).

## Fila vigente após AUD-02.3 (23/12/2026)

1. **Revisão das entregas AUD-02.1/AUD-02.2/AUD-02.3:** conferir os relatórios
   `docs/engenharia-contexto/AUD-02-1-INVENTARIO-CONTEXTO.md`,
   `docs/engenharia-contexto/AUD-02-2-MEMORIA-E-EGM.md` e
   `docs/engenharia-contexto/AUD-02-3-MCPS-SKILLS-E-AGENTES.md` e o estado da branch
   `docs/aud-02-1-context-inventory` no Git (a criação de PR Draft ficou bloqueada nesta
   estação por ausência de `gh`/credencial). Decidir as recomendações, os achados
   `CTX-TOOLS-001+` e as decisões D12–D19 da AUD-02.3, além das 11 decisões do item 14 da
   AUD-02.2. Não fazer merge automático nem push na `main`.
2. **AUD-01 encerrada como ciclo documental:** AUD-01.4 foi parcialmente concluída na
   execução original; AUD-01.5 concluída e integrada (merge `4c009a64`). MASTER 03A/03A.1
   estão encerradas e não se retomam por registro histórico.
3. **AUD-02.3 concluída (auditoria):** MCPs, skills, agentes, plugins, integrações, custo de
   contexto e compatibilidade entre IDEs inventariados no relatório próprio. Nenhuma
   instalação/ativação de MCP, plugin, skill ou hook foi feita; correções dos achados
   `CTX-TOOLS` exigem missão/decisão própria (D12–D19).
4. **AUD-02.4 — apenas proposta, não iniciada:** escopo sugerido na seção 23.3 do relatório da
   AUD-02.3 (memórias nativas das IDEs sem ler conteúdo privado; desenho de piloto local de AI
   Memory; canonização de procedência de skills/lock; autenticação/PR Draft; EGM no
   Antigravity). Só começa com pedido explícito do titular e, quanto a AI Memory, após decisão
   sobre D2/D6/D7 da AUD-02.2.
5. **AI Memory e PR #1 — decisão pendente:** manter o cenário E com operação padrão A
   (não instalar AI Memory agora, não mesclar a PR #1; preservá-la como histórica). Se o
   titular autorizar piloto local B, exigir: uma estação/um harness, versão fixada,
   `data_dir` dentro de `<RAIZ>/.workspace/`, embeddings `none` ou locais, sem LLM externo,
   sem captura automática, `--plan` antes de `--apply`, backup/restauração e isolamento por
   marca/projeto. Servidor remoto C só após prova de valor e revisão de segurança.
6. **EGM — manter e decidir evolução:** manter o bundle `.agents/plugins/egm/` (0.1.1,
   commit `70406c4d`, 87 arquivos, 8 skills) íntegro e verificado offline; não atualizar para
   v0.2.0, não instalar adapter OpenCode nem mexer no plugin Antigravity “unmatched” (bundle
   instalado divergente: 92 arquivos/601.140 B) sem decisão própria. Lembrar que EGM é
   protocolo de engenharia, não memória, e que o scratchpad deve ficar em
   `<RAIZ>/.workspace/` (não fora da árvore).
7. **Decisões do titular pendentes:** relatório AUD-02.2, item 14 (D1–D11: destino da PR #1;
   instalar ou não AI Memory; nome canônico do projeto; markers de marca; perfil
   `central-marketing-marcasalao`; embeddings/LLM; retenção/captura; atualização do EGM;
   plugin Antigravity; acesso para criar PR Draft; escopo da próxima auditoria) e relatório
   AUD-02.3, seção 21.2 (D12–D19: priorização dos achados `CTX-TOOLS`; cânone do
   `skills-lock.json`; bundle EGM do Antigravity; permissões Postiz por canal; trusts das
   IDEs; registro do MCP do Studio; acesso para PR Draft; escopo AUD-02.4).
8. **MASTER 04 — `PARCIAL_LOCAL`, não consolidado:** preservar e, só com autorização
   explícita, decidir o destino dos 13 HTML no checkout principal e 11 no worktree
   `hf06f5`, dos 17 scripts em `.workspace/tmp/hf-master-04/` e do diagnóstico em
   `.workspace/logs/hf-master-04/diagnostico_falhas.md`. Backup AUD-01 disponível em
   `.workspace/archives/aud-01/20261222-0902/` (local).
9. **MASTER 04-R — `VERIFICACAO_PARCIAL`:** três scripts em
   `.workspace/tmp/hf-master-04r/`; não há homologação. Ausência de F2/G2 (e H) conforme
   auditoria anterior permanece pendência, assim como os defeitos audiovisuais conhecidos de
   F/G. Não corrigir nesta frente documental.
10. **Investigação HyperFrames futura:** não iniciada; escopo e decisão dependem do titular.
    Não há relatório dedicado da HF-FIRST-06F em `docs/hyperframes-criativo/`.
11. **Consolidação documental remanescente (P-09) e decisões do titular (P-10):** revisar
    aderência dos R42 (5), TEMPORAL-02, BACKLOG criativo, README criativo e plano de
    finalização; manter avisos de histórico/desatualizado/pendente até decisão. D1–D3 do
    checklist de decisões (identidade visual externa, analytics oficial, checklist final),
    aderência funcional dos presets R4.2, aprovação de campanhas e teste em dispositivo
    físico seguem humanos e abertos. Nada disso autoriza produção, publicação ou agendamento.
12. **Itens humanos preservados de rodadas anteriores:** avaliação das candidatas do lab
    (A/B/C/D/E/F/G) sem campanha iniciada; B06.2/B24.3/B30.4 (NOT RUN) e B06.3 (FAIL
    histórico) permanecem registros datados. Para qualquer entrega documental futura,
    validar com `python -B tools/validate_docs.py`,
    `python -B -m unittest tools.tests.test_validate_docs -v`,
    `python -B -m unittest tools.tests.test_run_tests -v` e `git diff --check`.