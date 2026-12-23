# Skills e Compatibilidade — HF-004

**Data:** 28/11/2026. **Runtime de referência:** HyperFrames 0.9.103.
Este documento distingue skills instaladas, skills próprias e componentes do registry.
Um componente de motion não é uma skill; um espelho documental não é um executor.

## 1. Skills HyperFrames presentes no checkout

| Skill / família | Compatibilidade | Decisão no projeto |
|---|---|---|
| `hyperframes`, `hyperframes-core` | Compatível | Contrato principal de composição e render |
| `hyperframes-cli` | Compatível | CLI pinado; preferida ao `npx latest` |
| `hyperframes-registry` | Compatível | Catálogo e instalação seletiva com lock |
| `hyperframes-animation`, `hyperframes-keyframes` | Compatível | Apoio a timelines, câmera e transições |
| `hyperframes-creative`, `hyperframes-studio` | Compatível | Apoio à direção e ao fluxo de estúdio |
| `media-use`, `hyperframes-audio` | Requer override | Não usar áudio, TTS, música ou preservação de faixa sonora |
| `reverse-any-video`, `style-sampling` | Restrito | Recursos Pro/rede; não ativados nesta tarefa |
| `figma` | Condicional | Somente com fonte autorizada; não usado no Reel v4 |
| `slideshow` | Não aplicável ao vídeo curto | Não confundir deck com composição de motion |
| `remotion-to-hyperframes` | Não aplicável | Não há migração Remotion no escopo |

A presença dos manifestos em `.agents/skills/` comprova disponibilidade local, não
aprovação de todos os recursos. As skills oficiais podem sugerir som ou legendas; a
política do projeto prevalece: VIDEO CLEAN, sem áudio e sem legendas narrativas queimadas.

## 2. Seis skills operacionais próprias

| Skill | Papel | Executor / referência |
|---|---|---|
| `creative-director` | Tese, arco narrativo, tokens e intenção de motion | `references/direcao-template.md` |
| `storyboard-motion-director` | Converter cenas em `beatPlan` contínuo | `scripts/beat-plan-gen.py` |
| `registry-scout` | Selecionar componentes e manter hashes do lock | `scripts/update-lock.py` |
| `brand-visual-compliance` | Gate técnico de marca, claims e VIDEO CLEAN | `scripts/validate-brand.py` |
| `motion-quality-reviewer` | Validar sidecars, timing e seekability estática | `scripts/check-motion.py` |
| `campaign-factory` | Orquestrar pedido, composição, gates, render e entrega | `scripts/verify-delivery.py` |

Os executáveis estão em `.agents/skills/<nome>/`. Os espelhos em
`docs/hyperframes-criativo/skills-proprias/<nome>/SKILL.md` são cópias documentais para
consulta. Verificação AUD-02.3R (23/12/2026): os seis pares têm **blob Git idêntico** e
**conteúdo textual equivalente** (6/6); na working tree Windows os bytes crus diferem apenas
por final de linha (`.agents/` em CRLF por `core.autocrlf`, espelhos em LF pela regra
`docs/**/*.md text eol=lf`) — não são arquivos fisicamente idênticos byte a byte no checkout.
A redação original da HF-004 (“6/6 idênticos byte a byte”) descrevia o conteúdo, não os
bytes do checkout; detalhes em
[AUD-02-3R-REVISAO-E-INTEGRIDADE.md](../engenharia-contexto/AUD-02-3R-REVISAO-E-INTEGRIDADE.md) §6.

## 3. Compatibilidade operacional

- **Entrada:** `VideoRequest` v1 aceita `none` e `slow-zoom` no gerador versionado.
  Intenções como `push-in`, `match-cut`, `typewriter` e `mask-reveal` são referência
  criativa; exigem evolução explícita do contrato antes de entrar no gerador.
- **Saída:** 1080×1920, 30 fps, H.264, zero áudio. Narração PT-BR em TXT separado.
- **Motion:** timelines pausadas, `seek(...)`, registro em `window.__timelines`, sem
  aleatoriedade não semeada ou dependência de rede.
- **Marca:** `frame.md` → `brand-kit.json` → `guardrails.json`; não editar o guardrail
  para aprovar uma peça reprovada.
- **Registry:** instalar somente com autorização e rede; recalcular o lock é offline.
  Hash íntegro não prova licença, qualidade visual ou aprovação comercial.
- **Aprovação:** nenhuma skill substitui revisão visual, editorial ou comercial humana.

## 4. Evidência da suíte própria

`skills-hf004-verify-03.log` registra `Ran 12 tests in 7.350s`, `OK` e
`EXIT_CODE=0`. O teste `test_02_no_default_timed_subtitle_requirement` verificou as
seis skills e seus espelhos contra exigência padrão de SRT. Isso não altera o estado
das aprovações humanas.

## 5. Skills comunitárias

Nenhuma skill comunitária externa foi incorporada ao HF-004. Os nove componentes do
registry instalados são artefatos de motion, não skills. Uma futura skill comunitária
deve passar por revisão de procedência, licença, compatibilidade 0.9.103, ausência de
dependências remotas em runtime e conflito com VIDEO CLEAN antes de ser admitida.
