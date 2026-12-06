# Pacote R4-MARCA-SALAO-PRIMEIRA-CAMPANHA — índice

- Campanha: `r4-agenda-por-profissional-001` (código interno R4) · tenant `marca-salao`
- Peça: reel/short vertical 1080×1920, 30 fps, 25 s, 5 cenas — política VIDEO CLEAN (sem áudio, narração em TXT separado)
- Data de fechamento do pacote: 05/12/2026 · sessão autônoma R4 (IDE 1) · worktree `.workspace/worktrees/r4`
- Caminho do pacote: `<RAIZ>/02-reels-shorts/r4-agenda-por-profissional/pacote-avaliacao/`
- Estado: **AGUARDANDO APROVAÇÃO DO TITULAR** — sem publicação, sem agendamento, sem merge.

## Os 14 itens da missão

| # | Item | Arquivo neste pacote | Estado |
| --- | --- | --- | --- |
| 1 | Briefing consolidado | [01-briefing-e-plano.md](01-briefing-e-plano.md) (§1–§5) | pronto |
| 2 | Plano | [01-briefing-e-plano.md](01-briefing-e-plano.md) (§6, plano de fases A–N) | pronto |
| 3 | Roteiro visual | [02-roteiro-visual.md](02-roteiro-visual.md); canônico máquina: [pedido-r4-agenda-por-profissional.video-request.json](../pedido-r4-agenda-por-profissional.video-request.json) | pronto |
| 4 | Narração TXT | [03-narracao.txt](03-narracao.txt); canônico: `04-legendas/r4_agenda_por_profissional_001_narracao.txt` na raiz do repositório (versão gerada pelo adaptador na Fase H) | pronto |
| 5 | MP4 candidato | [04-mp4-candidato.status.md](04-mp4-candidato.status.md) | **pendente** — render de 1 clique pelo titular (bloqueio de navegador documentado) |
| 6 | Capa (se prevista) | — | **não prevista** (declaração abaixo) |
| 7 | Legenda sugerida | [05-legenda-facebook.txt](05-legenda-facebook.txt) · [06-legenda-instagram.txt](06-legenda-instagram.txt) | rascunho para aprovação |
| 8 | CTA/destino verificados | [07-cta-e-destinos.md](07-cta-e-destinos.md) | pronto |
| 9 | Lista de mídias e licenças | [08-midias-e-licencas.md](08-midias-e-licencas.md); canônico: `midias-e-licencas.md` | pronto |
| 10 | Manifesto | [09-manifesto.json](09-manifesto.json); canônico: `provenance.json`; complementares: `midia/composition-report.json` e `campanha-r4.editorial.json` | pronto |
| 11 | Hashes | [10-hashes.sha256](10-hashes.sha256) (pacote) + SHA-256 das mídias dentro do manifesto | pronto |
| 12 | Relatório de revisão técnica | [11-revisao-tecnica.md](11-revisao-tecnica.md); canônico em `.workspace/logs/r4/fase-ij-revisao.md` | pronto |
| 13 | Checklist de aprovação humana | [12-checklist-aprovacao-humana.md](12-checklist-aprovacao-humana.md) | pronto |
| 14 | Registro de restrições | [13-registro-de-restricoes.md](13-registro-de-restricoes.md) | pronto |
| + | Anexo operacional (fluxo Studio e bloqueio de render) | [14-anexo-fluxo-studio-e-bloqueio-render.md](14-anexo-fluxo-studio-e-bloqueio-render.md); canônico em `.workspace/logs/r4/fase-g-studio.md` | pronto |

## Declarações obrigatórias do pacote

1. **Sincronização:** o pacote está **versionado no Git** (pasta dentro da árvore do projeto, não em `.workspace/`), portanto sincroniza entre estações. Não há item do pacote restrito a `.workspace/` — os dois documentos que originalmente só existiam em logs (revisão técnica e anexo Studio) foram copiados para cá e são preservados em commit.
2. **MP4 candidato:** ainda **não existe**. O render pela via oficial (Video Studio) está bloqueado por falha de inicialização do Chrome nesta estação, documentada com 10 hipóteses testadas no anexo 14. O work do Studio está reabrível e as mídias de cena já normalizadas; o titular renderiza com o procedimento mínimo do anexo (1 clique). O MP4 produzido vai parar em `.workspace/studio/works/r4-agenda-por-profissional/deliveries/hyperframes/`, que **não sincroniza** por Git — se aprovado, deve ser movido para a pasta versionada acordada ou compartilhado por canal próprio, porque MP4 grande não é versionado na branch de código (regra da missão; precedente: as entregas de `02-reels-shorts/deliveries/` também não versionam MP4).
3. **Capa (item 6):** não prevista nesta campanha. A peça é reel 9:16 sem arte de capa/feed aprovada; a endcard v2.9.1 da NS-001 está registrada apenas como referência de identidade e não entra no quadro (`frame.md` veda misturar a paleta de feed com a paleta de vídeo; pendência de identidade P1 continua com o titular).
4. **Cópias fiéis aos canônicos:** os itens 4 (TXT), 9, 10, 12 e o anexo são cópias literais dos canônicos listados na tabela. Igualdade provada por **blob Git idêntico** (portável entre estações, conferido em 05/12/2026: 5/5). Em caso de divergência futura, vale o canônico.
5. **Legendas sugeridas (item 7):** são rascunhos para aprovação do titular; nada foi publicado ou agendado. Padrão de chamada por rede segue a regra de 19/10/2026 e a campanha aprovada mais recente (01/11/2026).
6. **Mídias de cena:** as 5 mídias (`midia/r4-m*.mp4`, ~457 KB no total) ficam na pasta da campanha, referenciadas pelo manifesto com SHA-256 — são material de reprodutibilidade, não artefato pesado.
7. **Verificação de integridade:** `sha256sum -c 10-hashes.sha256` dentro desta pasta (estado de trabalho de 05/12/2026). Hashes de texto variam com o fim de linha da estação (`core.autocrlf=true`); a integridade canônica dos textos é o blob do Git, e os MP4/PNG são byte-idênticos em qualquer estação — detalhes no cabeçalho do próprio manifesto.
