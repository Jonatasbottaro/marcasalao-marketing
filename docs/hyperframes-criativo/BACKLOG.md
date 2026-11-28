# Backlog — HF-004

**Data:** 28/11/2026. Itens são ordens de trabalho, não autorização automática de
publicação, commit ou push. Prioridade P0 bloqueia liberação; P1 bloqueia robustez ou
rastreabilidade; P2 é evolução opcional.

## P0 — Bloqueios de entrega

| ID | Pendência | Evidência | Critério de aceite |
|---|---|---|---|
| B02 | Reconcililiar testes de revisão/clean | **Concluído na HF-004.1**: contratos SRT 400/404 e peças 6/4 corrigidos; regressão ampla posterior verde | Manter os casos negativos legados e a ausência de SRT no modo clean |
| B04 | Aprovação estética, editorial e comercial | `brand-v4-verify.json`: três aprovações `false` | Revisor/data/decisão registrados para a versão exata |
| B05 | Validação final do post e quatro cards | Hashes/dimensões passaram; aceite final pendente | Revisão visual de conteúdo, crop, CTA, marca e resolução dos cinco PNGs |
| B06 | Resolver desvio Arial → Arimo | Arimo local usado no v4; Arial bold normativa | Fonte normativa aplicada ou exceção humana explícita e registrada |

## P1 — Robustez e rastreabilidade

| ID | Pendência | Evidência | Critério de aceite |
|---|---|---|---|
| B10 | Pacote final e verificação de entrega | ZIP preliminar com 153 entradas passou em CRC, 15 itens, hashes, zero áudio e check offline; versão final `hyperframes-hf004-1-campaign-v4-final.zip` deve ser gerada do HEAD commitado | MP4, PNGs e narração separada verificados; hashes e linhagem no manifesto; veredito externo vinculado ao hash final |

## Concluídos na HF-004.1

| ID | Resultado | Evidência |
|---|---|---|
| B01 | Regressão ampla aprovada: 75 testes, 0 falhas, 1 skip por privilégio de symlink; exit code 0 | `.workspace/logs/hf004/regression-native-08.log` |
| B03 | Hash/linhagem reconciliados: MP4 canônico técnico `058c8827…f7dff`, PSNR 64,576685 dB e SSIM 0,999800 | `.workspace/logs/hf004/mp4-equivalence-review.json` |
| B07 | `check --strict` do projeto canônico aprovado: zero erros; aviso `film_silent` e informativo `audio_none` esperados em VIDEO CLEAN | `.workspace/logs/hf004/check-v4-strict-current.json` |
| B09 | Ficha completa e prova executável/renderizada dos itens registry consolidadas | `REGISTRY-E-COMPONENTES.md`; `registry-consumption-recheck-01.log`; provas A/B em `registry-render/` |
| B12 | Testes legados preservados; VIDEO CLEAN não exige SRT e usa `kind=narration` | Regressão ampla e contratos de revisão/clean |
| B08 | Wrappers aceitam `HYPERFRAMES_TASK` validado; padrão `hf001` preservado; nomes com caminho ou `..` rejeitados | `.workspace/logs/hf004/wrapper-env-default-01.log`, exit code 0 |
| B11 | `UnicodeDecodeError` em threads resolvido: leitura de subprocesso com `encoding="utf-8", errors="replace"`; regressão final sem exceções de decodificação | `.workspace/logs/hf004/regression-native-08.log`, `OK (skipped=1)` |

## P2 — Evoluções não bloqueantes

| ID | Item | Condição para iniciar |
|---|---|---|
| B13 | Qualificar variáveis de composição e batch | Caso de uso aprovado e matriz de compatibilidade 0.9.103 |
| B14 | Avaliar 3D, shaders, Lottie, WAAPI ou Anime.js | Prova controlada, sem dependência remota e com revisão de performance |
| B15 | Admitir skill comunitária | Procedência, licença, segurança e compatibilidade VIDEO CLEAN revisadas |
| B16 | Reduzir ambiguidade de nomes de demonstração | Decisão editorial sobre Studio Bella/Meu Salão nas telas, sem alterar a decisão de marca |

## Ordem sugerida

1. B06/B05/B04: revisar tipografia, PNGs e frames; colher aprovação humana.
2. B10: conferir a tentativa preliminar preservada e o pacote final vinculado ao HEAD,
   com hashes, linhagem, extração isolada e veredito externo.
3. Commit/push normal da branch somente no fluxo autorizado; nenhum merge, publicação ou deploy.

Não usar B04 como atalho: aprovação humana não corrige falha técnica. Não usar gate
verde como substituto de B04: aprovação comercial não torna uma regressão vermelha verde.
