# HF-FIRST-05H.1 — Revisão documental, provas finais e preparação da integração (14/12/2026)

Base: `origin/main` `ef5b6237` (merge PR #71 `2b447fde` + docs pós-merge) ·
Branch: `fix/hf-first-05h1-recovery-visual` · Worktree: `.workspace/worktrees/hf05h1` ·
**Sem merge nesta missão** (PR preparada para decisão do titular) · **Zero chamadas reais de IA**
(`stub-only`/orçamento 0) · **Zero renders** (proibidos nesta missão).

## 1. Estado Git verificado no início

Checkout principal limpo em `main`=`origin/main`=`ef5b6237`; nenhuma branch
`*05h1*` pré-existente (local ou remota) e nenhum diff local a preservar;
worktrees hf02–hf05h preservadas. Candidatos A/B presentes em
`.workspace/creative-lab/hf06a/` (9 arquivos/candidata) com hashes conferindo
nos `render-record.json` — reutilizados como fixture, sem regenerar nada.

## 2. Reconciliação documental

Fonte canônica do estado: **topo vigente de `docs/contexto/ESTADO-ATUAL.md`**,
lido a partir de `docs/contexto/README.md` (índice central). Os demais
documentos passam a apontar para ele em vez de repetir SHAs.

| Documento | Declaração encontrada | Evidência | Ação |
|---|---|---|---|
| `contexto/ESTADO-ATUAL.md` | Topo na 05G, base `b6b1110` | `main=ef5b6237` com 05H integrada (#71) | Cabeçalho atualizado + seção vigente 05H/05H.1 no topo; histórico preservado |
| `contexto/HANDOFF.md` | Topo na 05G | idem | Seção vigente 05H.1 no topo |
| `contexto/PROXIMOS-PASSOS.md` | "PR da 05G pendente" no topo | #70/#71 mergeadas | Fila vigente no topo (revisão da PR 05H.1 pelo titular; HF-FIRST-06 comercial; dispositivo físico opcional) |
| `planejamento/FINALIZACAO-HYPERFRAMES-FIRST.md` | Último estado 05G | 05H integrada | Seção 05H/05H.1 no topo |
| `contexto/README.md` | Sem 05H, sem evidências locais do lab | matriz 3.0 + `.workspace/creative-lab/hf06a` | Bloco "Estado vigente (fonte principal)" + linhas na tabela de fontes |
| `docs/README.md`, `MAPA-DOCUMENTAL.md` | Sem entradas 05G/05H/05H.1 | relatórios existem | Linhas/adendo novos |
| Matriz 05H (3.0) | B39.3/B43.2/B44.2/B49.1 NOT RUN | provas executadas nesta missão | Reclassificação **só** desses quatro, com evidência (§4) |
| Guia do painel | §05H presente | código pós-05H.1 | §05H.1 (comparar candidatas; recuperação por aba) |
| Candidatos A/B | "locais, sem versionamento" | hashes conferem nesta estação | Mantido; limitação de estação declarada |

Contradições corrigidas: topo dos três documentos de continuidade parados na
05G/base antiga; ausência da 05H nos índices; status do lab implícito.
Nenhum registro histórico foi apagado.

## 3. Defeito corrigido — recuperação de rascunho pendente

O código da 05H ocultava o aviso quando `baseVersion` do rascunho coincidia
com a versão atual, escondendo rascunho válido criado sobre a mesma base
(reproduzido antes da correção). Correção em `tools/studio/app.js`:

- oferta comparando o **snapshot de conteúdo** com o persistido (mesma base
  também oferece);
- servidor avançado é avisado e a base antiga é restaurada no cliente para o
  salvamento bater na guarda otimista (409), nunca sobrescrever em silêncio;
- registros **por trabalho e por aba** (`<trabalho>:<tabId>`): uma aba não
  sobrescreve nem apaga o rascunho divergente de outra; salvar remove só o
  próprio registro (e idênticos ao persistido);
- captura agendada não contamina o trabalho destino (hint de workId);
- registro corrompido/indisponível vira aviso claro com recuperação
  desabilitada e trabalho salvo preservado;
- renderer e captions mode incluídos na captura e restaurados na recuperação.

Durante a prova, a primeira versão da correção eliminou o defeito principal
mas manteve chave única por trabalho: o teste R04 expôs sobrescrita entre
abas; a refatoração por aba e a correção de um ponto de limpeza total no
salvamento fecharam o caso (ambos reproduzidos e reprovados antes).

## 4. Provas executadas (todas automatizadas, sem IA real e sem render)

Prova permanente: `tools/ci_studio_hf05h1_browser_proof.py` —
Chromium, Firefox e WebKit, servidor local com fila parada:

- **R01** mesmo conteúdo não oferece recuperação · **R02** rascunho na mesma
  base aparece, recupera sem enviar e persiste ao salvar · **R03** servidor
  avançou: aviso de conflito e nenhuma sobrescrita · **R04** duas abas: a
  escrita/salvamento de uma preserva o rascunho divergente da outra ·
  **R05** troca rápida de trabalho não contamina o destino · **R06** registro
  corrompido avisado · **R07** vídeo/carrossel/motion/captions/renderer na
  captura e na recuperação. **PASS nos 3 navegadores.**
- **Comparação:** tela dedicada no Studio (aba “Comparar candidatas”):
  selecionar duas produções da mesma marca, players com artefatos confinados
  ao workspace e `sha256` conferido com o manifesto, metadados e narração;
  cross-tenant recusado; sem-entrega e manifesto inválido sinalizados;
  avaliação/preferência salva como interna, com disclaimer explícito. **PASS.**
- **Pré-render:** trabalho válido, sem cenas (BLOQUEADO), falha de API com
  toast visível; o backend segue sendo o gate (enqueue valida snapshot/perfil
  no servidor; o checklist é informativo e orienta, não substitui a fila).
  **PASS.**
- **Visual Astryx:** 9 viewports (360×800 → 1920×1080) × 3 navegadores em
  home/conexões/comparação/saúde: **overflow horizontal 0 em todos**, 108
  capturas em `.workspace/logs/hf05h1/visual/` (locais, não versionadas),
  zero erros de console não esperados. Limitações declaradas: zoom do
  navegador não exercitado como eixo separado; **dispositivo físico segue
  NOT RUN** (sem aparelho nesta estação).

## 5. Matriz atualizada

B39.3, B43.2, B44.2 e B49.1 passam de NOT RUN a PASS **com a evidência acima**
(B49.1 = automatizado nos 3 navegadores/9 viewports; físico continua em
B30.4). Novo total: **137 PASS / 141 (97,2%)** · FAIL 1 histórico (B06.3) ·
NOT RUN 3 (B06.2 aceite real, B24.3, B30.4 dispositivo físico). Nenhum outro
critério foi reclassificado.

## 6. Limitações e próxima ação

- Evidências brutas (capturas, `browser-proof.json`, labs A/B) são **locais**
  (`.workspace/`), por estação; em outra estação os A/B precisam ser
  transferidos do computador que os produziu — nada foi fabricado aqui.
- Permanece NOT RUN o que depende de aparelho físico e de autorização de
  chamadas reais (matriz 3.0).
- **Próxima ação do titular:** revisar esta PR; o merge depende de
  autorização expressa posterior (nenhum merge foi feito nesta missão).
