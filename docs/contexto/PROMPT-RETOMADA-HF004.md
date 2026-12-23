# Prompt de retomada — HyperFrames HF-004 (outra IDE)

> **Registro histórico (nota AUD-01, 22/12/2026).** Prompt datado da HF-004
> (`HISTORICO`); não usar como instrução vigente. Use o protocolo
> [CONTINUIDADE-ENTRE-IDES.md](CONTINUIDADE-ENTRE-IDES.md) e o topo de
> [ESTADO-ATUAL.md](ESTADO-ATUAL.md). Este arquivo não autoriza trabalho.

Copiar e colar na nova IDE. Ajustar apenas o item entre `<…>` se a estação for diferente.
Este prompt **não** autoriza merge, deploy, publicação, instalação de dependências,
atualização do HyperFrames nem mudança de código fora do escopo que o titular definir.

---

```text
Retomar a Operação HyperFrames (HF-001 → HF-004.2) do repositório
marcasalao-marketing, na branch codex/hyperframes-creative-hf004.

1. Resolva a raiz com `git rev-parse --show-toplevel` e trate esse caminho como <RAIZ>.
   Não grave nem assuma caminho absoluto de outra máquina. Nada do projeto pode ser criado
   ou mantido fora de <RAIZ>; auxiliares ficam em <RAIZ>/.workspace/ (worktrees, clones,
   logs, tmp, tools, archives), conforme o AGENTS.md.

2. Coloque a estação em dia: `git fetch origin --prune` e
   `git rev-parse origin/codex/hyperframes-creative-hf004`. Confira também
   `git worktree list --porcelain`, `git status --short --branch` e
   `git log --oneline 75f8ca9..HEAD`. A base desta linha é 75f8ca9
   (HEAD de codex/hyperframes-core-migration); os commits da HF-004.1 são f956631,
   2c15f57 e 296c130, seguidos dos commits documentais da HF-004.2 (`c20fdae`, `c1bcc54`). Se o remoto tiver
   commits que você não conhece, leia-os antes de agir; não presuma que são seus.

3. Leia, nesta ordem: docs/contexto/CONTINUIDADE-HF004-OUTRA-IDE.md (documento mestre),
   docs/migracao-hyperframes/CRONOLOGIA-OPERACOES.md (linha do tempo por rodada),
   docs/hyperframes-criativo/README.md, HANDOFF.md, BACKLOG.md, PLANO-DE-TESTES.md,
   EVIDENCIAS.md e GUIA-DO-OPERADOR.md.

4. Antes de executar qualquer comando do motor, carregue o confinamento:
   ROOT="$(git rev-parse --show-toplevel)"; export HYPERFRAMES_TASK=hf004;
   source "$ROOT/renderers/hyperframes/config/env.sh". Render sempre pelos wrappers
   (`hf.sh` / `hf-project.sh` / `hf-adapter.sh`), nunca `npx` cru e nunca `source` do
   env.sh em shell interativo fora desse fluxo.

5. Trate a campanha v4 como rascunho interno (PARCIAL). O Reel canônico técnico é
   058c88277ac669d2edebacd26866137316f8dabc1bcdbd195abff8e6b6fa7dff (1080×1920, 30 fps,
   24 s, 0 faixas de áudio) e o hash nativo do projeto é
   db2ffe0ac8fcc7060df57688a60f5b5eadde6cf3ccd198b3b5305cb7dcd4d1c4 (23 arquivos).
   Aprovações visual, editorial e comercial estão false. Não publicar, não agendar,
   não promover a versão.

6. A primeira tarefa de valor é a revisão humana da versão exata: os cinco PNGs em
   renderers/hyperframes/deliverables/, a transição de 16 s, a legibilidade móvel, a UI
   financeira, o CTA, o crop e a identidade demonstrativa (Studio Bella). Gate técnico
   verde não substitui isso, e aprovação humana não corrige falha técnica.

7. Depois, a decisão tipográfica: Arial (normativa do tenant) × Arimo (desvio local
   temporário usado no v4). Não trocar a fonte antes da decisão.

8. Trabalhe os três achados da revisão independente descritos em
   docs/hyperframes-criativo/REVISAO-INDEPENDENTE-PENDENCIAS.md: RIP-01 (alta, escape de
   caminho por symlink em assertInsideRoot), RIP-02 (média, varredura estática não cobre
   requisições montadas em runtime), RIP-03 (baixa, data:/blob: tratados como arquivo
   local). **Reproduza ou refute cada um antes de corrigir**, com testes negativos, e
   verifique Windows e Ubuntu quando o teste exigir link simbólico. Não contorne gates
   para fazer um teste passar.

9. Verifique a questão de licença dos componentes do registry e dos assets
   (docs/hyperframes-criativo/REGISTRY-E-COMPONENTES.md §2): o lock não guarda licença,
   versão nem commit por item. **Ausência de licença declarada não é autorização
   comercial.**

10. Separe evidência por plataforma: a regressão de 75 testes (0 falhas, 1 skip de symlink
    por privilégio, exit 0) foi executada no Windows. Não declare compatibilidade
    multiplataforma sem rodar em Ubuntu/GitHub Actions; o gate
    .github/workflows/hyperframes-validation.yml continua rascunho `workflow_dispatch`
    e sua promoção é decisão do titular.

11. Se faltar evidência nesta estação, saiba que `.workspace/` não sincroniza. Os
    artefatos locais necessários (ZIP final 8e62383e…, veredito package-hf004-1-final-
    verification.json, reel reconciliado, regression-native-08.log, comparação HF-003.6 ×
    HF-004, empacotador package_hf004_1.py) estão listados na seção J do documento mestre.
    Peça a transferência explícita ao titular; não os recrie "de cabeça" nem invente hash.

12. Não troque a branch do checkout principal: ele pertence a outra linha de trabalho e
    tem alterações não commitadas de outro agente (tools/render_local.py e arquivos
    NS-001 v2). Use a worktree .workspace/worktrees/hf004 ou crie worktree nova somente
    dentro de <RAIZ>/.workspace/worktrees/.

13. Ao alterar o projeto nativo, lembre: qualquer byte muda o hash, e o hash precisa estar
    na allowlist técnica `internal-draft` do tenant. Nova revisão técnica ≠ aprovação
    visual, editorial ou comercial. No modo VIDEO CLEAN não existe SRT por padrão
    (artifact-text 400, /media 404) e o vídeo sai com zero faixas de áudio, com a narração
    PT-BR em TXT separado.

14. Termine a rodada do mesmo modo: documentação reconciliada com o que foi realmente
    executado, commits seletivos (sem `git add .`, sem MP4/ZIP/cache/segredos), push
    **normal** para a branch autorizada, SHA remoto conferido, `git status --short` limpo,
    e o handoff obrigatório do AGENTS.md no retorno final — incluindo a frase de
    confirmação de que nenhum arquivo foi criado ou mantido fora de <RAIZ> e a declaração
    explícita de qualquer exceção do harness em pasta temporária externa.

Pendências que continuam sendo do titular, não do agente: PRs formais e ordem de
integração entre codex/hyperframes-core-migration e codex/hyperframes-creative-hf004,
merge na main, promoção do gate de CI, publicação/agendamento de qualquer peça.
```

---

## Fontes citadas neste prompt

- [CONTINUIDADE-HF004-OUTRA-IDE.md](CONTINUIDADE-HF004-OUTRA-IDE.md) — estado, artefatos, restrições
- [../hyperframes-criativo/REVISAO-INDEPENDENTE-PENDENCIAS.md](../hyperframes-criativo/REVISAO-INDEPENDENTE-PENDENCIAS.md) — RIP-01/02/03
- [../migracao-hyperframes/CRONOLOGIA-OPERACOES.md](../migracao-hyperframes/CRONOLOGIA-OPERACOES.md) — linha do tempo
- [../hyperframes-criativo/GUIA-DO-OPERADOR.md](../hyperframes-criativo/GUIA-DO-OPERADOR.md) — operação do Studio e gates
- [../hyperframes-criativo/BACKLOG.md](../hyperframes-criativo/BACKLOG.md) — pendências priorizadas
