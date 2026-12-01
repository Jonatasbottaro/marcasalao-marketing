# Tokens de marca — mapa de consulta

A fonte canônica é sempre o tenant ativo. Este mapa ajuda a localizar os campos; não autoriza alterar tokens nem substituir os arquivos normativos.

| Token | Frame | Brand-kit |
|---|---|---|
| Fundo / superfície | `colors.background`, `colors.surface` | `palette.background`, `palette.surface` |
| Primária / secundária / acento | `colors.primary`, `colors.secondary`, `colors.accent` | `palette.primary`, `palette.secondary`, `palette.accent` |
| Texto principal / muted | `colors.textPrimary`, `colors.textMuted` | `palette.textPrimary`, `palette.textMuted` |
| Header | `colors.headerBg`, `components.headerOverlay` | `headerOverlay.bgColor`, `headerOverlay.textColor` |
| Tipografia | `typography.fontFamily`, `titleWeight`, `bodyWeight` | `typography` |
| Áudio | `audio` | `audioPolicy`, quando existir |
| Entrega clean | `captions` | `audioPolicy`, quando existir |

## Valores atuais do Marca Salão

- Background `#121620`; surface `#222C40`.
- Primary `#F5C107`; secondary `#4F8CFF`; accent `#28B463`.
- Texto principal `#F5F7FA`; muted `#B4C0D2`; header `#0E121C`.
- Arial, títulos e corpo em bold.
- Header: `MARCA SALAO` + `AGENDAMENTO ONLINE`.

Confirme esses valores no tenant antes de cada campanha. Não misturar a paleta escura de vídeo com a identidade teal/menta da arte estática de feed.

## Política de entrega

VIDEO CLEAN significa MP4 sem áudio, sem legendas narrativas queimadas e sem legenda temporizada obrigatória. A narração PT-BR fica em TXT separado sob `04-legendas/`. Títulos, destaques, chips e CTA são textos gráficos editoriais permitidos.

## Guardrails

Leia a lista completa em `guardrails.json`. Há bloqueios para alegações de automação/mensagens, desempenho financeiro garantido, redução de faltas e UI de pagamento/cobrança. A normalização de caixa e acentos não autoriza flexibilizar o sentido da regra.
