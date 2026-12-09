# Fase D — Inventário e uso de skills existentes (R4.2)

**Execução:** 06/12/2026, 19:10Z. Sessão `4aa6d18b-a787-42da-a485-81c7b5e5407c` | runId
`c9094ffe-ae9a-4a85-b9d5-2e55ad2e21d4` | item `T-044` | attempt `dcf3465a-8c85-45a2-8000-b98777f838ba`.
**§ missão:** §8 (linhas 461–495 da fonte integral; `docs/planejamento/R42-MISSAO-presets-comerciais.md:461-495`).
**Documento versionado desta fase:** `docs/planejamento/R42-SKILLS-E-USO.md` (118 linhas, 0 glifos CJK/cirílicos).

## Critério de aceite do item

> `.workspace/logs/r42/fases/D.md` com a tabela Skill|Aplicação|Evidência e nenhuma instalação executada (confirmar
> por git status e ausência de novos pacotes).

Este arquivo cumpre a parte da tabela; a comprovação de "nenhuma instalação" está na Seção "Não instalação".

## Tabela Skill | Aplicação | Evidência

| Skill | Aplicação | Evidência |
|---|---|---|
| `campaign-factory` | Ciclo orquestrado que o instanciador de preset e o aceite de entrega devem reproduzir | `SKILL.md:12-21`; `scripts/verify-delivery.py`; `test_07`/`test_08` ok |
| `creative-director` | Fronteira constante (tese/arco/tokens) × variável (cena/texto/mídia) do preset | `SKILL.md:12-20`; `references/direcao-template.md` |
| `brand-visual-compliance` | Gate de marca/claims/clean já existente por instância | `SKILL.md:20-41`; `scripts/validate-brand.py`; `test_05`/`test_06` ok |
| `motion-quality-reviewer` | Contrato de sidecar `.motion.json` e seekability reutilizado sem novo verificador | `SKILL.md:12-37`; `scripts/check-motion.py`; `test_09` ok |
| `storyboard-motion-director` | `beatPlan` já carrega `variables` por cena — objeto de valores que a R4.2 instancia | `SKILL.md:19-32`; `scripts/beat-plan-gen.py`; `test_10` ok |
| `registry-scout` | Lock SHA-256 offline e seleção por catálogo; padrão de integridade da Fase I | `SKILL.md:16-44`; `scripts/update-lock.py`; `renderers/hyperframes/hyperframes.lock.json`; `test_11`/`test_12` ok |
| `hyperframes` | Regra canônica "copy, brand colours and swappable media are variables" | `SKILL.md:35-43` (linha 41) |
| `hyperframes-core` | Semântica de variáveis, bindings declarativos, `--{id}` CSS, `data-variable-values` por instância | `references/variables-and-media.md:7-56` (`:30-33`, `:52-53`, `:58-61`) |
| `hyperframes-animation` | Regras atômicas de motion + auditoria `animation-map.mjs` | `SKILL.md:14-24,64-80`; prova 144 tweens em `r41-candidato-c/qa-audiovisual-r41.md:36` |
| `hyperframes-cli` | `render --batch`, `--variables`, `--variables-file`, `--strict-variables`, `compare`, `timeline`, `history`, pin `--cli-version` | `SKILL.md:12,35-44,62-74`; `references/compare-and-batch.md:72-105` |
| `hyperframes-registry` | `add --vars` grava `data-variable-values` no host: uma fonte, muitos valores | `SKILL.md:19-25,51-56` |
| `hyperframes-creative` | `frame.md`/`design.md` como verdade de marca; beats; `contrast-report.mjs` | `SKILL.md:23-49` |
| `hyperframes-audio`, `media-use` | Disponíveis com override: nenhum uso de áudio/TTS/música | `SKILLS-E-COMPATIBILIDADE.md:16` |
| `embedded-captions`, `music-to-video`, `talking-head-recut`, `pr-to-video`, `product-launch-video`, `faceless-explainer`, `general-video`, `motion-graphics`, `video-use` | Presentes e **não usados** na R4.2 (política clean / fora do escopo de motor) | `.agents/skills/` (31 pastas); §5 do documento versionado |
| `style-sampling`, `reverse-any-video`, `figma`, `slideshow`, `remotion-to-hyperframes`, `microsoft-foundry` | Não ativados (Pro/rede/fora do escopo); `style-sampling` serve de análogo editorial preset→episódio | `SKILLS-E-COMPATIBILIDADE.md:17-20`; `style-sampling/SKILL.md:10-16` |
| arquitetura/qualidade, testes, revisão de interface | **Não existem no repositório** — só no harness; metodologia da R4.2 deve ser versionada em doc+teste, não em plugin | `ls .agents/skills/` sem item dessas famílias |

## Comandos e saídas relevantes

- `git rev-parse --show-toplevel` (checkout principal) → `C:/Users/Usuario/Documents/GitHub/marcasalao-marketing`.
- `sha256sum .workspace/tmp/r42/missao-r42-original.txt` → `0568c963…4c5376` (igual ao contrato).
- Inventário: 31 pastas com `SKILL.md`; 6 próprias; 9 em `skills-lock.json`
  (`heygen-com/hyperframes@cfaefdc5` + `computedHash`); **16 presentes sem entrada no lock**.
- `grep` de consumidores dos scripts de skill fora de `.agents/skills/`: `validate-brand.py`, `check-motion.py`,
  `verify-delivery.py`, `beat-plan-gen.py`, `update-lock.py` aparecem em `docs/hyperframes-criativo/`,
  `docs/auditorias/AUDITORIA-ARQUITETURA-E-DUPLICACOES-N001-2026-12-01.md:204-205` e nas evidências
  `02-reels-shorts/r4-agenda-por-profissional/` — ou seja, **já usados**, não só documentados.
- `grep -n "add_argument" tools/render_hyperframes.py` (linhas 400–419): **nenhum** `--variables`,
  `--variables-file` ou `--batch`. A costura da parametrização está ausente aqui (não no motor).
- CLI 0.9.103 instalada (inspeção somente-leitura em `.workspace/worktrees/r41`, versão confirmada `0.9.103`):
  `dist/chunk-ZTIYP2J5.js:78,87,145`; `dist/batchRender-CBCQLLZP.js:93,203`;
  `dist/chunk-F6WIA74F.js:371,520`; `dist/render-F5IRWJQH.js:775,779`.
- `python .agents/skills/brand-visual-compliance/tests/test_hf004_skills.py` → `Ran 12 tests in 5.305s`,
  `FAILED (failures=6)`. As 6 falhas são todas subtestes de `test_01` (identidade byte a byte do espelho).
- Diagnóstico das 6 falhas (Python, somente leitura): os 6 pares são **idênticos após normalizar CRLF→LF**;
  `core.autocrlf=true` nesta estação e `git check-attr` mostra `text: set, eol: lf` apenas para os espelhos em
  `docs/hyperframes-criativo/skills-proprias/**`, enquanto `.agents/skills/**` está sem atributo.
  Nenhuma asserção foi enfraquecida; nenhum `.gitattributes` foi tocado.
- `ls renderers/hyperframes/node_modules` nesta worktree → inexistente (não versionado).

## Idempotência verificada antes de executar

`.workspace/logs/r42/fases/D.md` não existia e `docs/planejamento/R42-SKILLS-E-USO.md` não existia; HEAD da branch
era `6562d94` (Fase C) e nenhum run anterior cobriu a §8.

## Arquivos alterados

- **Versionado (novo):** `docs/planejamento/R42-SKILLS-E-USO.md`.
- **Versionado (índices):** linha da missão R4.2 em `docs/README.md` e linha nova em
  `docs/governanca/MAPA-DOCUMENTAL.md`.
- **Só em `.workspace/` (classe "local de estação", não sincroniza):** este log e o log do run em
  `.workspace/logs/r42/runs/`.

## Não instalação

- Nenhum comando de instalação foi executado: sem `npm install`, `pip install`, `hyperframes add`, `init`,
  `skills` install, `npx`, download ou instalação global.
- Nenhuma escrita em `.agents/skills/`, `skills-lock.json`, `docs/hyperframes-criativo/skills-proprias/`,
  `renderers/hyperframes/` ou `node_modules/`.
- Ausência de novos pacotes confirmada por `git status --short` na worktree: apenas os dois arquivos de índice e o
  documento novo desta fase; `node_modules` continua inexistente; nenhum outro arquivo rastreado alterado.

## Render

Nenhum render. Nenhum MP4/SRT/narração gerado (fase de leitura). Política VIDEO CLEAN permanece intacta.

## Bloqueios reais

Nenhum bloqueio impeditivo. Quatro lacunas registradas para as próximas fases no documento versionado (§6):
runtime ausente na worktree, 16 skills sem entrada no `skills-lock.json`, gate de identidade byte a byte sensível
a CRLF/LF, e `VideoRequest` v1 restrito a `none`/`slow-zoom`.

## Estado declarado no TaskFlow

`completed` — todos os critérios do item comprovados (tabela presente, nenhuma instalação, ausência de pacotes
confirmada por `git status`).
