# R4.1 — Fase G: Ressalvas editoriais e identidade (candidato C)

Registro por ressalva das soluções aplicadas no candidato C, com proveniência da mídia e escopo intocado. Fonte técnica dos recortes: `renderers/hyperframes/compositions/marca-salao/r41-candidato-c/assets/provenance.json` (SHA-256 reais de fontes e derivados).

## F-P1 — "Cliente não identificado"

- **Decisão:** recorte, não falsificação. Nenhum texto foi criado ou editado na imagem.
- **Implementação:** os topos dos dois cartões da cena 4 derivam de `CAP-02-inapp-semana-scroll.png` com recorte de 48/47 px que remove a linha problemática:
  - `cartao-confirmado-topo.png` — região (77,450,309×48), 2.91x lanczos → 900×140.
  - `cartao-concluido-topo.png` — região (77,350,309×47), 2.91x lanczos → 900×137.
- **Evidência:** snapshot beat-08 (cena 4 em 18s) mostra os cartões com hora + serviço, sem a linha removida.
- **Verificação:** snapshots em `renderers/hyperframes/compositions/marca-salao/r41-candidato-c/.hyperframes/artifacts/snapshots/` (evidência local, git-ignored).

## F-P2 — Sino e menu do app

- **Decisão:** reenquadramento por recorte; nada escondido sobreposto.
- **Implementação:** a captura ampliada da cena 2 (`agenda-filtro-sem-header.png`) usa recorte nativo 1:1 (48,520,990×710) de `CAP-03-v24-filtro.jpg`, abaixo do cabeçalho do app — menu e sino ficam fora do quadro.
- **Evidência:** beat-04 (cena 2 em 7s).

## F-P3 — Mariana Silva (fixture)

- **Decisão:** manter o nome fictício, com marcação de ambiente demonstrativo visível.
- **Implementação:** o dropdown "Mariana Silva" aparece nas cenas 2 e 3 (derivações de CAP-03); a captura exibe "Studio Bella – Demonstração" e cada cena com captura tem microcopy "Ambiente de demonstração — Studio Bella" (28px). Endcard repete "Imagens de ambiente de demonstração".

## F-B1 — Chips de pagamento

- **Decisão:** fora do pacote. Foco integral na agenda por profissional; nenhuma cena exibe elemento de pagamento.

## Identidade P1 — paleta canônica de vídeo

| Token | Valor | Uso nas 5 cenas |
| --- | --- | --- |
| bg | `#121620` | fundo com gradiente radial discreto |
| headerBg | `#0E121C` | barra superior (réplica do compose.mjs) |
| surface | `#222C40` | painéis e cartões |
| primary | `#F5C107` | barras de destaque, anéis, chips, domínio |
| secondary | `#4F8CFF` | acentos de texto dentro das capturas (originais) |
| accent | `#28B463` | chip CONFIRMADO |
| texto | `#F5F7FA` / `#B4C0D2` | títulos / microcopy |

- Nenhuma cor da paleta de feed foi misturada; teal/menta (NS-001) permanece exclusivo desse pacote.
- Tipografia: Arimo (OFL 1.1) vendorizada como "Marca Salão Sans", byte a byte de ns001-hf-v11 — desvio declarado do tenant.
- Gate: `validate-brand.py --tenant tenants/marca-salao ... --json` → `ok:true` (2026-12-06), com aprovações visual/editorial/comercial `false` reservadas ao titular.

## Escopo intocado

- Salão02 (aplicação), dados reais e o candidato B não foram alterados; as fontes CAP-02/CAP-03 são fixtures de demonstração já versionadas do pacote NS-001, referenciadas por hash.
- Nenhuma captura foi desenhada ou editada manualmente — todas derivadas por ffmpeg (crop + scale lanczos + setsar=1) a partir das fontes hashadas.
