# Campanhas — Tenant Meu Salão (White-label)

Configurações de campanhas white-label do tenant **Meu Salão** (`meu-salao`).

- Brand kit: [`../brand-kit.json`](../brand-kit.json)
- Guardrails: [`../guardrails.json`](../guardrails.json)
- Fixture editorial: [`../fixtures/fixture-editorial-meu-salao.json`](../fixtures/fixture-editorial-meu-salao.json)

## Campanhas

| Arquivo | Foco | Cenas | Duração |
| --- | --- | --- | --- |
| `camp-saas-demo-meu-salao-001.json` | Jornada pública de agendamento em `/booking/meu-salao-modelo` até a agenda interna em `/gestor/agenda` | 6 | 30,0 s |
| `camp-saas-demo-meu-salao-002.json` | Rotina exclusiva da agenda interna em `/gestor/agenda`: visão do dia, por profissional e status manual | 6 | 30,0 s |
| `camp-meu-salao-002.json` | Vitrine pública em `/booking/meu-salao-modelo` e rotina interna em `/gestor/agenda` | 6 | 30,0 s |

- `camp-saas-demo-meu-salao-001.json`: `saas-demo`, 6 cenas, `30.0s`, sem áudio `-an`. Superfícies `/booking/meu-salao-modelo` (`public-booking`) e `/gestor/agenda` (`manager-agenda`); cliente fictícia Patrícia Gomes (`serv-ms-001`, `prof-ms-001`).
- `camp-saas-demo-meu-salao-002.json`: `saas-demo`, 6 cenas, `30.0s`, sem áudio `-an`. Sem superfície pública: todas as cenas em `/gestor/agenda` (`manager-agenda`).
- `camp-meu-salao-002.json`: `saas-demo`, 6 cenas, `30.0s`, sem áudio `-an`. Superfícies `/booking/meu-salao-modelo` (`public-booking`) e `/gestor/agenda` (`manager-agenda`); cliente fictícia Renata Siqueira (`serv-ms-003`, `prof-ms-003`).

Índice conferido contra os três JSONs desta pasta em 22/12/2026 (AUD-01.1).
