---
name: brand-visual-compliance
description: "Valida tokens de marca, guardrails e política VIDEO CLEAN de composições Marca Salão. Use em revisões de frame.md, brand-kit.json, guardrails.json, VideoRequest ou HTML antes do render."
---

# Brand & Visual Compliance

## Overview

Aplique o gate técnico de marca depois da composição e antes do render. A fonte normativa é o frontmatter de `tenants/<tenant>/frame.md`, reconciliado com `brand-kit.json` e `guardrails.json`; prosa e preferências pessoais não substituem esses contratos.

## VIDEO CLEAN

- O MP4 deve ter zero faixas de áudio; exporte somente vídeo com `-an`.
- Não insira legendas narrativas queimadas.
- Entregue a narração em PT-BR, por cena e tempos, em TXT separado sob `04-legendas/`.
- Preserve textos gráficos editoriais: títulos, destaques, chips, badges e CTA.
- Legendas temporizadas não são requisito padrão; somente um pedido expresso altera esse modo.

## Execução

```bash
python .agents/skills/brand-visual-compliance/scripts/validate-brand.py \
  --tenant tenants/marca-salao \
  --request <caminho-video-request.json> \
  [--composition <caminho-composicao.html>] [--json]
```

O script:

1. Valida a estrutura e os tokens de `frame.md`, `brand-kit.json` e `guardrails.json`.
2. Compara paleta, tipografia e `headerOverlay` entre as fontes.
3. Exige áudio desabilitado, narração externa, reserva de faixa de legenda desativada e preservação dos textos editoriais.
4. Procura claims e elementos de UI proibidos no pedido e, quando informado, no texto visível do HTML.
5. Normaliza caixa e acentos para evitar bypass por variação gráfica.

Qualquer divergência encerra com código diferente de zero. Corrija a fonte ou a composição e execute novamente; não silencie o gate.

## Gates complementares

Execute também `hyperframes lint` e `hyperframes check` pelo wrapper local do projeto. Eles verificam estrutura e runtime; `validate-brand.py` não executa Chrome nem aprova layout.

## Limites de aprovação

O resultado positivo comprova apenas conformidade técnica e textual. Não constitui aprovação visual, editorial ou comercial humana. Registre essas revisões separadamente, com revisor e data reais.

## Resources

- `scripts/validate-brand.py` — gate determinístico, stdlib, sem PIL.
- `references/guardrails-checklist.md` — revisão manual e critérios de bloqueio.
