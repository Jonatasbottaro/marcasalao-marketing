# Notas de medição de checks via REST não autenticado (N-003, 02/12/2026)

Rota usada: `GET /repos/Jonatasbottaro/marcasalao-marketing/commits/<sha>/check-runs?per_page=30`.

## Medições válidas

| SHA | Arquivo | Resultado literal |
| --- | --- | --- |
| `6e8c125` | `checks-6e8c125-final.json` (09:23Z) | `total_count: 2` — `ubuntu-latest · render real` **completed/success**, `windows-latest · render real` **in_progress** (run `46873317521`) |
| `6e8c125` | `checks-6e8c125.json`, `checks-6e8c125-latest.json`, `checks-suites-6e8c125.json` (janela anterior) | 1 run de `push`, ambos os jobs em execução |
| `86157c5` | `checks-by-sha.json` | 1 run de `push` (render); job cancelado no teto de 45 min antes da correção |
| `ebc07da` | `checks-by-sha.json` | 3 runs de `push`: render + Astryx + contratos de plataforma |
| `577f63ab` | `checks-577f63ab-suites.json` | 8/8 `success` |

Fontes consultadas: `187.125.66.96` (IP da estação), sem token — nenhuma credencial foi lida,
armazenada ou transmitida.

## Limitação encontrada (medida, não presumida)

A partir de ~09:23Z a cota não autenticada do GitHub esgotou para este IP:

```
API rate limit exceeded for 187.125.66.96. (But here's the good news: Authenticated requests get a higher rate limit.)
```

Consequência precisa: as consultas a **`1e03673` e `07ff395` não produziram evidência**. O `total
None` visto no parser é o corpo do erro de cota, não "zero check runs". **A cobertura de push dos
dois commits documentais permanece não medida nesta estação** e deve ser lida na próxima janela
(cota ~60 req/h por IP) ou por uma sessão autenticada.

Alternativas autenticadas verificadas e descartadas nesta estação:

- MCP `GitHub`: expõe apenas ferramentas de issue/PR/repositório (`pull_request_read`,
  `create_pull_request`, `list_*`); **não há ferramenta de check-runs/workflow**.
- `gh` CLI: ausente (`command -v gh` sem resultado). Instalação de ferramenta portátil exigiria
  autorização e não é necessária para o fechamento.

## Regra operacional derivada

Consultar checks por SHA tem orçamento: `check-runs` + `check-suites` + `actions/runs` por 3–4 SHAs
já consome a cota horária não autenticada. Registrar o arquivo de resposta de cada leitura, e
tratar `message` de erro como **ausência de medição** — nunca como "sem checks".
