# Filtros do catálogo registry

## Por geometria

| Destino | Geometria | Tags úteis |
|---|---|---|
| Reel / Short | 1080×1920 | `vertical`, `portrait`, `mobile`, `reel` |
| Post | 1080×1080 | `square`, `social`, `card` |
| Horizontal | 1920×1080 | `landscape`, `wide`, `presentation` |
| Carrossel 4:5 | 1080×1350 | `portrait`, `editorial`, `card` |

Tags são pistas, não garantia de compatibilidade. Inspecione dimensões, viewport, assets e runtime do componente instalado.

## Por intenção

| Necessidade | Busca | Risco a verificar |
|---|---|---|
| Aproximação de mídia | `camera`, `dolly`, `zoom` | Crop e área segura |
| Revelação tipográfica | `typewriter`, `mask`, `text` | Legibilidade e duração |
| Transição | `transition`, `dissolve`, `push` | Sobreposição e seek |
| Destaque de interface | `focus`, `callout`, `mock-ui` | Não cobrir a prova |
| Encerramento | `logo`, `cta`, `endcard` | Aparência de botão clicável |

## Instalação responsável

- Use `renderers/hyperframes/scripts/hf.sh` quando disponível.
- Instale somente com autorização explícita e rede disponível.
- Não promova catálogo ou pacote como disponível offline.
- Confira licença/proveniência e dependências antes de usar.
- Após instalar, execute `update-lock.py`; esse passo é offline.

Hash íntegro não equivale a aprovação visual, editorial ou comercial.
