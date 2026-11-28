# Mapa de intenção de movimento

| Motion intent | Componente sugerido | Uso | Risco |
|---|---|---|---|
| `none` | composição editorial estática | Texto/mídia sem movimento de câmera | Monotonia se repetido |
| `slow-zoom` | `camera-dolly-zoom` | Escala contínua e seek-safe | Crop de elementos essenciais |
| `push-in` | `push-in` | Aproximação pontual | Salto de ritmo |
| `match-cut` | `match-cut` | Continuidade entre cenas | Falsa correspondência visual |
| `typewriter` | `typewriter` | Revelação de texto | Velocidade de leitura |
| `fade` | `transitions-dissolve` | Crossfade | Perda de contraste no meio |
| `slide` | `transitions-push` | Deslocamento direcional | Overflow e cropping |
| `mask-reveal` | `lt-mask-reveal` | Revelação por máscara | Estado final incompleto |

O `VideoRequest` v1 versionado nesta branch aceita somente `none` e `slow-zoom`. As demais intenções são referência criativa e exigem evolução de contrato antes de entrar no gerador.

## Regras de composição

- Uma intenção dominante por cena; evite acumular zoom, slide e máscara sem função narrativa.
- Use transform/opacity e timelines pausadas com `seek(...)`.
- Faça o conteúdo alcançar o estado final dentro da duração.
- Preserve textos gráficos editoriais; não os converta em legendas narrativas.
- Mantenha a narração em TXT externo e o MP4 sem áudio.

## Aprovação

O mapa orienta decisões técnicas. Crop, fluidez, legibilidade e qualidade final exigem revisão visual humana; aprovação comercial é separada.
