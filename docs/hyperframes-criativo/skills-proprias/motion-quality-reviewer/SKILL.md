---
name: motion-quality-reviewer
description: "Revisa sidecars .motion.json, timing e seekability de timelines HyperFrames antes do render. Use para auditoria técnica de animação, revelações, legibilidade e riscos de reprodução."
---

# Motion Quality Reviewer

## Overview

Aplique uma revisão técnica determinística antes do render. O script verifica contratos e padrões estáticos; snapshots, contraste e fluidez continuam exigindo inspeção visual humana.

## Execução

```bash
python .agents/skills/motion-quality-reviewer/scripts/check-motion.py \
  --project-dir <diretorio-composicao> [--json]
```

O script descobre todos os `*.motion.json` e valida:

- `duration` numérico positivo;
- `assertions` não vazio, com `appearsBy`, `before` ou `staysInFrame`;
- seletores presentes e `bySec` dentro da duração;
- HTML correspondente, com timeline GSAP pausada, registro em `window.__timelines` e `seek(...)`;
- slots do host contíguos, sem sobreposição, e duração total coerente com o sidecar.

Falhas retornam código diferente de zero e devem ser corrigidas antes do render.

## Checklist visual complementar

1. **Timing** — toda cena tem início e duração; lacunas são intencionais.
2. **Easing** — entradas suaves e saídas legíveis; evite movimento linear sem justificativa.
3. **Reveal** — o conteúdo alcança o estado final dentro da duração.
4. **Legibilidade** — headline legível na resolução final e contraste adequado.
5. **Crop** — `slow-zoom` não corta elementos essenciais.
6. **Performance** — prefira transform e opacity; evite animar layout.

## VIDEO CLEAN

O motion não pode inserir áudio nem legendas narrativas queimadas. Textos gráficos editoriais podem ser animados. A narração permanece em TXT separado e não cria faixa de legenda obrigatória.

## Limites

A análise estática não executa GSAP nem comprova o resultado renderizado. Não marque “aprovado visualmente” sem revisar frames reais; não infira aprovação comercial.

## Resources

- `scripts/check-motion.py` — validação estática de sidecars e seekability, stdlib.
- `references/assertion-snippets.md` — padrões de assertions e verificação visual.
