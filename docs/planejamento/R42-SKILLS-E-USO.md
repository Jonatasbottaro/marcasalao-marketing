# R4.2 Fase D — Skills e capacidades existentes: inventário e uso

**Data:** 06/12/2026. **Execução:** driver autônomo R4.2, sessão `4aa6d18b-a787-42da-a485-81c7b5e5407c`, item `T-044`.
**Fonte normativa:** §8 da missão (`docs/planejamento/R42-MISSAO-presets-comerciais.md:461-495`).
**Runtime de referência:** HyperFrames `0.9.103` (pin em `renderers/hyperframes/package.json:8-9` e `renderers/hyperframes/package-lock.json:574-577,1865-1869`).
**Base:** branch `feat/r42-presets-comerciais`, worktree `.workspace/worktrees/r42`, HEAD `6562d94`.

Este documento **estende** `docs/hyperframes-criativo/SKILLS-E-COMPATIBILIDADE.md` (HF-004, 28/11/2026) e não cria
um segundo inventário: a Seção 1 abaixo é o cruzamento das skills nomeadas pela §8 com a evidência desta estação.
Nenhuma skill ou componente foi instalado, atualizado ou removido nesta fase (Seção 7).

## 1. Tabela Skill | Aplicação | Evidência

| Skill | Aplicação ao objetivo R4.2 (preset reutilizável) | Evidência |
|---|---|---|
| `campaign-factory` | Modelo do ciclo completo (brief → direção → storyboard → composição → conformidade → motion → render → entrega); é o esqueleto do "instanciador" e da verificação de saída de uma instância de preset | `.agents/skills/campaign-factory/SKILL.md:12-21`; `scripts/verify-delivery.py`; testes `test_07`/`test_08` ok nesta estação |
| `creative-director` | Separa o que é constante no preset (tese, conceito, arco, tokens) do que é variável por campanha; alimenta a definição de preset (§E.1) e a lista de campos configuráveis (§F.3) | `.agents/skills/creative-director/SKILL.md:12-20`; `references/direcao-template.md`, `references/brand-tokens.md` |
| `brand-visual-compliance` | Gate determinístico já existente (tokens, claims, política clean) que toda instância de preset precisa continuar passando; não se cria validador de marca novo | `.agents/skills/brand-visual-compliance/SKILL.md:20-41`; `scripts/validate-brand.py`; testes `test_05`/`test_06` ok |
| `motion-quality-reviewer` | Contrato do sidecar `.motion.json` (assertions, `bySec`, seekability, slots contíguos) — componente de motion do preset já tem formato e verificador | `.agents/skills/motion-quality-reviewer/SKILL.md:12-37`; `scripts/check-motion.py`; teste `test_09` ok |
| `storyboard-motion-director` | Já produz `beatPlan` com `variables` por cena (mídia e textos editoriais) e narração externa — é o produtor do objeto de valores que a R4.2 precisa instanciar | `.agents/skills/storyboard-motion-director/SKILL.md:19-32`; `scripts/beat-plan-gen.py`; teste `test_10` ok |
| `registry-scout` | Seleção por catálogo com `hyperframes.lock.json` de SHA-256 recalculado offline; disciplina de integridade que a Fase I estende aos arquivos de preset | `.agents/skills/registry-scout/SKILL.md:16-44`; `scripts/update-lock.py`; `renderers/hyperframes/hyperframes.lock.json`; testes `test_11`/`test_12` ok |
| `hyperframes` (família, entrada) | Regra canônica já escrita: "Copy, brand colours and swappable media are variables (`data-var-text`, `data-var-src`, `var(--id)`)" — a R4.2 materializa essa regra, não a inventa | `.agents/skills/hyperframes/SKILL.md:35-43` (linha 41); contrato `:22-33` |
| `hyperframes-core` | Semântica exata das variáveis: declarações em `data-composition-variables` (array), valores em objeto keyed por id, bindings declarativos, `--{id}` como custom property, `data-variable-values` por instância em sub-composição, `window.__hyperframes.getVariables()` | `.agents/skills/hyperframes-core/references/variables-and-media.md:7-56`, em especial `:30-33`, `:52-53`, `:58-61` |
| `hyperframes-animation` | Regras atômicas de motion, adaptadores e auditoria por `animation-map.mjs`; fornece o vocabulário de `motionIntent` que a Fase F precisa casar com o contrato aceito pelo gerador | `.agents/skills/hyperframes-animation/SKILL.md:14-24,64-80`; prova real: 144 tweens mapeados em `02-reels-shorts/r4-agenda-por-profissional/r41-candidato-c/qa-audiovisual-r41.md:36` |
| `hyperframes-cli` | Loop de validação e, sobretudo, os comandos de reutilização: `render --batch`, `--variables`, `--variables-file`, `--strict-variables`, `compare`, `timeline --json`, `history` com receipt, pin `--cli-version` para job sem TTY | `.agents/skills/hyperframes-cli/SKILL.md:12,22,35-44,62-74`; `references/compare-and-batch.md:72-105`; `references/unattended.md` |
| `hyperframes-registry` | `catalog --query` (busca local) e `add --vars`, que grava `data-variable-values` no host: mecanismo nativo de "uma fonte, muitos valores" | `.agents/skills/hyperframes-registry/SKILL.md:19-25,51-56` |
| `hyperframes-creative` | `frame.md`/`design.md` como verdade de marca (frontmatter normativo), planejamento de beats e `contrast-report.mjs` — base dos slots de estilo do preset | `.agents/skills/hyperframes-creative/SKILL.md:23-49`; `references/design-spec.md`, `references/beat-direction.md` |
| `hyperframes-keyframes`, `hyperframes-studio`, `hyperframes-audio`, `media-use` | Disponíveis; **só** a parte visual é aplicável. `hyperframes-audio`/`media-use` exigem override de política (Seção 5) | `.agents/skills/hyperframes-audio/SKILL.md`; `docs/hyperframes-criativo/SKILLS-E-COMPATIBILIDADE.md:16` |
| `embedded-captions`, `music-to-video`, `talking-head-recut`, `pr-to-video`, `product-launch-video`, `faceless-explainer`, `general-video`, `motion-graphics`, `video-use` | Presentes no checkout e **não usados** pela R4.2: legendas queimadas, SRT e trilha são vetados pela política vigente; motion-graphics/video-use são alternativas de motor fora do escopo de reutilização | `.agents/skills/` (31 pastas); `docs/governanca/` política VIDEO CLEAN; Seção 5 |
| `style-sampling`, `reverse-any-video`, `figma`, `slideshow`, `remotion-to-hyperframes`, `microsoft-foundry` | Não ativados: recursos Pro/rede ou fora do escopo. `style-sampling` é, porém, o análogo conceitual de preset→episódio (uma fonte provada, muitos episódios) e serve de modelo editorial | `docs/hyperframes-criativo/SKILLS-E-COMPATIBILIDADE.md:17-20`; `.agents/skills/style-sampling/SKILL.md:10-16` |
| Skills de arquitetura/qualidade de código, de testes e de revisão de interface | **Ausentes do repositório.** Existem apenas como plugins do harness (`architecture-visualization:*`, `design-review:*`, `superpowers:test-driven-development`, `vercel:react-best-practices`) | `ls .agents/skills/` (31 itens, nenhum de arquitetura/teste/revisão); listagem de skills da sessão |

## 2. Consequência da última linha

A metodologia de arquitetura, teste e revisão de interface **não é portável**: quem a fornece é o harness de cada
estação, não a árvore versionada. Pelo `AGENTS.md` (portabilidade entre estações) e pelas classes de evidência do
contrato do driver, a R4.2 não pode apoiar um contrato de preset em skill de plugin. O que a Fase D determina é:
as decisões dessas áreas devem ser **escritas em documento versionado** (`docs/planejamento/R42-*.md`) e **fixadas em
teste versionado** (`tools/tests/`, `platform/tests/`), que é o que viaja entre estações. As skills de harness foram
usadas como lente de método nesta auditoria, sem se tornarem dependência.

## 3. Capacidade já existente e não consumida: variáveis e batch

Este é o achado central da fase e o insumo principal da Fase E.

| Fato | Prova |
|---|---|
| O motor suporta parametrização por variáveis com resolução idêntica em preview e render, e por instância em sub-composição | `.agents/skills/hyperframes-core/references/variables-and-media.md:33,52` |
| A versão pinada 0.9.103 **implementa** as flags, não apenas a documentação | inspeção somente-leitura do runtime instalado em `.workspace/worktrees/r41/renderers/hyperframes/node_modules/hyperframes` (versão `0.9.103`): `dist/chunk-ZTIYP2J5.js:78,87,145` (`--variables`/`--variables-file`, JSON inválido, abort `--strict-variables`), `dist/batchRender-CBCQLLZP.js:93,203` (`--batch`, abort estrito por linha), `dist/chunk-F6WIA74F.js:371,520` (mutua exclusão batch×variables, pluge de `strictVariables`), `dist/render-F5IRWJQH.js:775,779` (exemplos de uso) |
| O inventário HF-004 já classificava essa capacidade como **PENDENTE** | `docs/hyperframes-criativo/INVENTARIO-RECURSOS.md:56` ("Variáveis de composição / batch — PENDENTE: existem no CLI, mas não foram qualificados") e `:123` |
| A Fase C confirmou que nenhum módulo do projeto consome variáveis | `docs/planejamento/R42-AUDITORIA-ARQUITETURA.md` (matriz, ponto de variáveis) |
| A costura está ausente na entrada do wrapper de render | `tools/render_hyperframes.py:400-419` — argparse expõe `--input`, `--profile`, `--tenant`, `--quality`, `--workdir`, `--native-project`, `--out`, `--clean` e **não** expõe `--variables`, `--variables-file` nem `--batch` |

Leitura correta do achado: a R4.2 **não precisa de um segundo mecanismo de substituição de campos**. Precisa ligar o
mecanismo que o motor já tem à tooling do projeto (Fase E desenha, Fase F contratura, Fase G implementa).

## 4. Metodologias aplicadas ao desenho (transferência para as próximas fases)

| Metodologia (origem) | Transferência concreta | Fase |
|---|---|---|
| Separação tese/instância (`creative-director`) | O preset guarda estrutura, ritmo, tokens e funções narrativas; a instância guarda textos, mídia e CTA | E.1, E.2, F.1 |
| `variables` por beat (`storyboard-motion-director`) + contrato de variáveis (`hyperframes-core`) | Superfície de parâmetros do preset = declarações `{id,type,label,default}`; valores da instância = objeto keyed por id. Não criar camada própria de replace | E.3, F.3 |
| `data-variable-values` no host (`hyperframes-registry:54`, `variables-and-media.md:52`) | Instância **não** gera novo projeto nativo: mesmo HTML, valores diferentes. É o que mantém o hash nativo estável | E.6, I |
| `render --batch` + `manifest.json` por linha (`compare-and-batch.md:72-105`) | Roteiro do segundo cenário de homologação e do lote de renders, com auditoria por linha (status, output, erro, timing) | N.2, P |
| `--strict-variables` como erro de CI (`variables-and-media.md:54`, `compare-and-batch.md:102`) | Chave não declarada, mismatch de tipo e valor fora de `options` viram falha, não aviso | O |
| Sidecar `.motion.json` + `check-motion.py` (`motion-quality-reviewer`) | Motion do preset continua validado estaticamente por cena; nenhum verificador novo | F, H, O |
| `validate-brand.py` (`brand-visual-compliance`) | Conformidade de marca por instância, incluindo a política clean; é o gate H já existente | H, I |
| `registry-scout update-lock.py` (SHA-256, offline, recusa caminho fora do projeto) | Padrão de integridade a estender aos arquivos de preset, sem inventar segundo lock | I, J |
| Estados do registry (FUNCIONAL/PARCIAL/EXPERIMENTAL/NÃO INTEGRADO) | Vocabulário pronto para o estado de cada preset no catálogo | J |
| `compare` (baseline × candidate, máx. 16) | Superfície de revisão A/B; **não** é gate de qualidade | Q |
| `timeline --json` + `history begin/undo` com receipt | Operação reversível e auditável pelo operador | R |
| `campaign-factory verify-delivery.py` (MP4 via ffprobe, geometria, fps, duração, zero áudio, narração TXT) | Checklist de aceite de entrega de instância; já implementa o critério VIDEO CLEAN | S, §27 |

## 5. Conflitos de política resolvidos a favor do projeto

As skills oficiais sugerem áudio, música e legendas; a política vigente do projeto prevalece e já estava registrada:

| Conflito | Prevalência |
|---|---|
| `hyperframes` e `hyperframes-audio`/`media-use` pressupõem música/voz em filme acima de ~15 s | VIDEO CLEAN: zero faixa de áudio, exportar só vídeo com `-an` (`docs/hyperframes-criativo/SKILLS-E-COMPATIBILIDADE.md:16,22-24`; `AGENTS.md` regra de 26/11/2026) |
| `embedded-captions` e o modo legado de legenda queimada | Sem legenda narrativa queimada e sem SRT por padrão; narração PT-BR em TXT separado |
| `variables-and-media.md:69-104` documenta `data-has-audio`, `<audio>`, mixer | Documentação do motor, não autorização: o preset não declara áudio; o `film_silent`/`audio_none` do `check` é esperado (`INVENTARIO-RECURSOS.md:96-97`) |
| `style-sampling`/`reverse-any-video` exigem Pro e rede | Fora do escopo; nenhuma contratação, API paga ou download foi feito |

## 6. Riscos e lacunas abertos por esta fase

1. **Runtime ausente nesta worktree.** `renderers/hyperframes/node_modules/` não existe em
   `.workspace/worktrees/r42` (não versionado). A capacidade `--batch`/`--strict-variables` foi comprovada por
   inspeção do runtime instalado (`0.9.103`) de outra worktree, somente leitura. Toda fase que renderizar precisa de runtime
   instalado na própria worktree, com o `package-lock.json` pinado como fonte da versão.
2. **Procedência das skills é parcial.** `skills-lock.json` fixa 9 skills de
   `heygen-com/hyperframes@cfaefdc5` com `computedHash`; 6 são próprias do projeto; **16 pastas com `SKILL.md`
   estão presentes sem entrada no lock** — incluindo `hyperframes-core`, `hyperframes-animation`,
   `hyperframes-creative` e `hyperframes-keyframes`, que este inventário acabou de citar como fundamento. É um
   fato de integridade a tratar na Fase I, sem adicionar hash por conta própria.
3. **Identidade byte a byte é dependente da estação.** `test_01` do suíte de contratos das skills falhou 6 subtestes
   nesta máquina por divergência CRLF/LF (`.agents/skills/**` sai CRLF com `core.autocrlf=true`; os espelhos em
   `docs/hyperframes-criativo/skills-proprias/**` têm `eol=lf` via `.gitattributes`). O conteúdo é idêntico após
   normalizar. A mesma assimetria contamina qualquer gate de hash de arquivo — relevante para Fase I e O.
   Nenhuma asserção foi enfraquecida e nenhum `.gitattributes` foi alterado por esta fase.
4. **`VideoRequest` v1 só aceita `none` e `slow-zoom`.** As intenções extras mapeadas por
   `storyboard-motion-director` exigem evolução explícita do contrato (`SKILL.md:47`), o que a Fase F precisa
   decidir antes de a Fase G prometer motion parametrizável.

## 7. Atestado de execução

- Nenhuma instalação foi executada: sem `npm install`, sem `pip install`, sem `hyperframes add`, sem `skills`
  install, sem download. Nada foi escrito em `.agents/skills/`, `skills-lock.json`,
  `docs/hyperframes-criativo/skills-proprias/` ou `renderers/hyperframes/`.
- Provas desta estação: `python .agents/skills/brand-visual-compliance/tests/test_hf004_skills.py` → `Ran 12 tests
  in 5.305s`, `FAILED (failures=6)`, todas as 6 falhas em `test_01` por CRLF/LF (Seção 6.3); os demais 11 testes
  passaram, inclusive `test_02` (sem exigência padrão de SRT), `test_03` (recursos referenciados existem),
  `test_04` (scripts stdlib com `--help`) e os contratos de script `test_05`–`test_12`.
- Verificação de não-instalação: nenhum pacote novo; `git status --short` antes do commit desta fase mostra apenas
  os arquivos de documentação listados no log de fase.
- Nenhum servidor, Chrome ou processo em segundo plano foi iniciado; nenhum render executado (fase de leitura).
- Arquivos versionados por esta fase: este documento, `.workspace/logs/r42/fases/D.md` (log local de fase, classe
  "local de estação"), e as linhas de índice em `docs/README.md` e `docs/governanca/MAPA-DOCUMENTAL.md`.
