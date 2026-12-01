# Proveniência das mídias — Reel v4 (HF-004.1)

Data da revisão: 28/11/2026. Escopo: somente os recortes efetivamente usados no Reel v4.
As capturas completas continuam preservadas como fonte, mas não são aprovadas para
exibição integral neste vídeo.

## Autorização e natureza dos dados

- Fonte: `02-reels-shorts/hf-piloto-001-organizacao-agenda/fontes/`.
- O [README da campanha](../../02-reels-shorts/hf-piloto-001-organizacao-agenda/README.md)
  registra cinco capturas reais autorizadas do ambiente demonstrativo, com dados
  fictícios do salão Studio Bella.
- A [decisão MKT-BRAND-001](../decisoes/MKT-BRAND-001-marca-salao-meu-salao-studio-bella.md)
  confirma que Studio Bella é um salão fictício de demonstração.
- Licença registrada no contrato de origem: `owned`.
- Nenhuma tela foi inventada, reconstruída ou alterada semanticamente. Os derivados
  abaixo são recortes retangulares das capturas autorizadas.

## Bloqueio das capturas completas

A inspeção visual encontrou conteúdo proibido ou inadequado nas cinco capturas
inteiras: indicadores de pagamento, “A pagar”, “Pago”, “No-show”, ações financeiras,
valores e/ou o overlay de depuração “10 Issues”. Também foram rejeitados os primeiros
recortes amplos porque ainda preservavam parte dessas áreas.

Esses arquivos não devem ser referenciados diretamente pelo Reel v4. Não é permitido
ampliar, reposicionar ou trocar o recorte de modo a reexpor as áreas excluídas.

## Derivados autorizados para o rascunho interno

| Ativo | Fonte | Retângulo na fonte (`x,y,w,h`) | Dimensões | SHA-256 do derivado | Conteúdo visível |
|---|---|---|---|---|---|
| `hook-hero-safe.jpg` | `CAP-01-painel-1080x1920.jpg` | `0,85,1080,250` | 1080×250 | `67ac0126ca3d089451e8f1e777caa601411b8ea852c97e54a031af355a10f2ad` | Boas-vindas e identificação “Studio Bella – Demonstração” |
| `agenda-week-safe.jpg` | `CAP-02-semana-1080x1920.jpg` | `0,80,1080,560` | 1080×560 | `4643fdf660b30db2a0c1c2494dac30104ad62662832af1f81ac27bc4deb40258` | Cabeçalho da agenda, período e alternância Dia/Semana/Mês |
| `time-slot-final.jpg` | `CAP-03-dia-1080x1920.jpg` | `80,882,500,48` | 500×48 | `af9530e626492142bc9a70353f1d429a1f070ef539938a8fc71034b48dd1c32c` | Horário real 09:00–12:30 |
| `appointment-service-safe.jpg` | `CAP-08-detalhes-1080x1920.jpg` | `160,375,740,350` | 740×350 | `8f0a5e7e2ee72ee62c8e96978d269a3d06c9b8890dd9c3600848b491a63db631` | Cliente fictício não identificado, serviço e profissional |
| `appointment-status-final.jpg` | `CAP-10-confirmado-1080x1920.jpg` | `150,175,780,105` | 780×104 | `ce57e3871f8c36a92b7e46fd008d14f3b34cab21357a3352a1355045c3acc14a` | Cabeçalho do agendamento, data e status “Confirmado” |

Hashes das fontes:

| Fonte | SHA-256 |
|---|---|
| `CAP-01-painel-1080x1920.jpg` | `765e856379217ff8cceaf18c348bfda5aa4c67d47d2355d43926cf9125cef16a` |
| `CAP-02-semana-1080x1920.jpg` | `c531c10d2aaf001ab0170079aa12370003e33171883e8fecc166bae93ba02f2e` |
| `CAP-03-dia-1080x1920.jpg` | `4b95500a09e764362da7f955459ed5937a6097fcc0235703b26cc72f27691c7f` |
| `CAP-08-detalhes-1080x1920.jpg` | `75d0bdad7f5a4c535f4c93adaf5a2489eaa97bf9efc44109757fafb78f24f66c` |
| `CAP-10-confirmado-1080x1920.jpg` | `aa9c8af05b4e0855b547a22be439b45f91bebb75d5308544b3fd8b56a865607e` |

## Estado de revisão

- Inspeção visual dos derivados: concluída pelo agente em 28/11/2026.
- Correspondência com a interface real: confirmada por recorte fiel, sem edição de texto.
- Dados fictícios e autorização de fonte: confirmados documentalmente.
- Aprovação estética humana: **pendente**.
- Liberação comercial: **bloqueada até aprovação humana** e até a validação final do pacote.
- Um validador textual não substitui a inspeção de pixels; os testes negativos devem
  barrar referências às capturas completas e aos recortes rejeitados.
