# Templates — HF-004

**Data:** 28/11/2026. Estes templates descrevem contratos; não substituem o código
versionado nem o catálogo de componentes. Para componentes, hashes e estados de
integração, consultar o inventário e [REGISTRY-E-COMPONENTES.md](REGISTRY-E-COMPONENTES.md).

## 1. Reel de produto — seis beats / cinco slots nativos

Template-mestre para um Reel vertical de 24 s. A timeline editorial tem seis beats;
o host nativo do v4 agrupa os beats de agendamento em um único slot de 8 s.

| Parâmetro | Valor |
|---|---|
| Formato | 1080×1920, 30 fps, 24 s, 720 frames |
| `beatPlan.durationSeconds` | 24 |
| Beats editoriais | 0–4, 4–8, 8–12, 12–16, 16–20, 20–24 |
| Slots nativos | 0–4, 4–8, 8–12, 12–20, 20–24 |
| Áudio | nenhum; exportar com `-an` |
| Legenda narrativa | TXT separado; sem queima e sem SRT por padrão |

### `beatPlan` mínimo

Exemplo válido para **um beat de 4 s**; para o Reel de 24 s, o gerador deve produzir
seis beats contíguos com a duração total de 24000 ms.

```json
{
  "schemaVersion": 1,
  "requestId": "hf004-exemplo",
  "planId": "hf004-exemplo-beat-plan",
  "title": "Exemplo de beat",
  "locale": "pt-BR",
  "durationMs": 4000,
  "durationSec": 4,
  "beatPlan": [
    {
      "beatId": "hook",
      "sceneId": "hook",
      "compositionId": "hf004-exemplo-hook",
      "order": 1,
      "startMs": 0,
      "durationMs": 4000,
      "endMs": 4000,
      "startSec": 0,
      "endSec": 4,
      "narrativeFunction": "hook",
      "motionIntent": "none",
      "component": "editorial-static",
      "transition": "cut",
      "variables": {
        "mediaId": "midia-exemplo",
        "caption": "Sua agenda, mais organizada.",
        "title": "Sua agenda, mais organizada."
      },
      "narration": "Sua agenda, mais organizada."
    }
  ],
  "metadata": {
    "status": "draft",
    "generatedBy": "storyboard-motion-director/scripts/beat-plan-gen.py",
    "technicalOnly": true,
    "humanReviewRequired": true,
    "approvals": { "visual": false, "editorial": false, "commercial": false }
  }
}
```

O gerador atual aceita `none` e `slow-zoom` como `motionIntent`. Intenções como
`push-in`, `match-cut`, `typewriter` e `mask-reveal` são referência criativa/nativa;
não passá-las ao gerador como se já fossem suportadas.

## 2. `VideoRequest` mínimo

Exemplo estrutural de uma cena. Substituir o caminho de mídia por um arquivo real,
autorizado e relativo à raiz antes de executar.

```json
{
  "schemaVersion": 1,
  "id": "hf004-exemplo",
  "project": "platform/examples/projects/marca-salao-social.project.json",
  "title": "Exemplo VideoRequest",
  "locale": "pt-BR",
  "profiles": ["instagram-reels-video"],
  "media": [
    {
      "id": "midia-exemplo",
      "path": "<caminho-relativo-autorizado>",
      "type": "image",
      "origin": "<origem-verificada>",
      "license": "owned"
    }
  ],
  "scenes": [
    {
      "id": "hook",
      "durationMs": 4000,
      "mediaId": "midia-exemplo",
      "caption": "Sua agenda, mais organizada.",
      "narration": "Sua agenda, mais organizada.",
      "title": "Sua agenda, mais organizada.",
      "narrativeFunction": "hook",
      "motionIntent": "none"
    }
  ]
}
```

O exemplo não autoriza mídia nova, publicação ou alteração de guardrails. O modo clean
é aplicado pelo fluxo HyperFrames; não há campos de áudio/SRT a adicionar por hábito.
Para HyperFrames nativo, usar o caminho relativo do projeto e o mesmo `--workdir` real
no adaptador.

## 3. Estrutura de uma subcomposição

```text
compositions/<cena>.html
compositions/<cena>.motion.json
```

O HTML deve conter:

- dimensão explícita e `data-composition-id` único;
- CSS inline ou referências locais válidas;
- GSAP local com hash fixo;
- timeline pausada e registrada em `window.__timelines`;
- nenhum `tl.play()` ou dependência de URL remota.

O sidecar deve declarar IDs existentes, `appearsBy`, `before` e `staysInFrame`, além de
timings compatíveis com a duração da cena. Animação declarada que não existe no HTML,
ou elemento declarado inexistente, é falha.

## 4. Sidecar de exemplo

```json
{
  "duration": 4,
  "assertions": [
    {
      "kind": "appearsBy",
      "selector": "[data-qa='headline']",
      "bySec": 1.4
    },
    {
      "kind": "staysInFrame",
      "selector": "[data-qa='headline']"
    }
  ]
}
```

Ajustar o seletor ao template. A safe zone do Reel v4 é `y 288–1248` e, abaixo de
`y=840`, limite direito 780. O sidecar não substitui a inspeção visual de crop nem
autoriza conteúdo fora da área segura.

## 5. Checklist de entrega

1. `index.html` + sidecar de todas as cenas + narração PT-BR.
2. Fontes, imagens, GSAP e demais referências locais; symlinks bloqueados.
3. `check` técnico, validação de marca e inspeção visual dos frames.
4. FFprobe: H.264, resolução/fps/duração corretos e zero áudio.
5. Hash nativo, hash da mídia e linhagem do render registrados.
6. Aprovação visual, editorial e comercial humanas antes de publicação.
7. PNGs de feed e cards com hash/dimensão revisados separadamente.

O v4 é a instância de referência. Alterar duração, número de cenas ou formato exige
atualizar o host, o sidecar e as evidências; não apenas o texto do briefing.
