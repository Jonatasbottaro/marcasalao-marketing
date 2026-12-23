# Campanhas — Tenant Marca Salão

Configurações de campanhas multi-tenant do projeto **Marca Salão** (`marca-salao`).

- Brand kit: [`../brand-kit.json`](../brand-kit.json)
- Guardrails: [`../guardrails.json`](../guardrails.json)
- Fixture editorial: [`../fixtures/fixture-editorial-marca-salao.json`](../fixtures/fixture-editorial-marca-salao.json)
- Piloto de referência anterior (Etapa 1): `02-reels-shorts/ns002-piloto-01/`

## Campanhas

| Arquivo | Foco | Cenas | Duração |
| --- | --- | --- | --- |
| `camp-saas-demo-marca-salao-001.json` | Jornada pública de agendamento em `/booking/marca-salao-modelo` até a agenda interna em `/gestor/agenda` | 6 | 30,0 s |
| `camp-saas-demo-ns001-agenda-001.json` | Rotina exclusiva da agenda interna em `/gestor/agenda`: visão do dia, filtros, status manual e busca por cliente | 6 | 30,0 s |

- `camp-saas-demo-marca-salao-001.json`: `saas-demo`, 6 cenas, `30.0s`, sem áudio `-an`. Superfícies `/booking/marca-salao-modelo` (`public-booking`) e `/gestor/agenda` (`manager-agenda`); cliente fictícia Ana Beatriz Souza (`serv-001`, `prof-001`).
- `camp-saas-demo-ns001-agenda-001.json`: `saas-demo`, 6 cenas, `30.0s`, sem áudio `-an`. Sem superfície pública: todas as cenas em `/gestor/agenda` (`manager-agenda`).

Índice conferido contra os dois JSONs desta pasta em 22/12/2026 (AUD-01.1).
