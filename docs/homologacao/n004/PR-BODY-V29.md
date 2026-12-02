## Resumo

Produz a candidata **NS-001 v2.9** do Marca Salão aplicando as três decisões humanas de 02/12/2026 e as oito correções da N-004, sem tocar em motor, contratos ou plataforma.

- **Master:** 22,000 s · 1080×1920 · 30 fps · h264/yuv420p · **0 faixas de áudio** · 297.105 bytes
- **SHA-256:** `c2230a68affed5a529d284708166dab742fd5181d1fe9d4587a9bb1009376893`
- **Determinismo:** 9 arquivos idênticos em três produções independentes
- **Guardrails:** 0 violações no texto efetivamente visível, com verificação de elementos de UI

## O que mudou

| Cena | v2.8 | v2.9 |
| --- | --- | --- |
| 1 | cartão com chip "A pagar" | prova recortada antes dos chips |
| 2 | 3 estados (incluía "No-show") | 2 estados reais: Confirmado e Concluído |
| 3 | "Studio Bella – Demonstração", fora da área segura | recorte da área de filtros, sem o nome, dentro da área segura |
| 4 | placa branca de 417 px, texto em y 1224 | sem placa, texto em y 1190 |

Fade final de 0,5 s **mantido** por decisão do titular; nada foi alterado em `platform/`, `tools/` ou nos contratos.

## Arquivos

- `02-reels-shorts/ns-001-reels-organizacao-agenda/editorial-v29/` — manifesto, pedido e a arte de endcard corrigida
- `04-legendas/ns001_roteiro_001_v29_narracao.txt` — narração P-A ajustada, sem áudio no master
- `docs/homologacao/n004/NS001-HOMOLOGACAO-V29.md` — relatório A–O, V-01..V-13 e A-01..A-10

## Não está incluído

Publicação, agendamento, aprovação do master, merge e mídia versionada. O MP4 não entra no Git: existe apenas em `.workspace/` nesta estação, por política do projeto. D-N1 continua aberta — o hash acima é o que ela deve registrar se aprovar este corte.
