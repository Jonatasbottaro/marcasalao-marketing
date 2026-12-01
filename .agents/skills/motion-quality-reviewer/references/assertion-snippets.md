# Padrões de assertions e seekability

## Sidecar válido

```json
{
  "duration": 4,
  "assertions": [
    { "kind": "appearsBy", "selector": "#headline", "bySec": 1.2 },
    { "kind": "before", "a": "#headline", "b": "#cta" },
    { "kind": "staysInFrame", "selector": "#media-window" }
  ]
}
```

Regras:

- `duration` é positivo e finito.
- `appearsBy.bySec` fica entre zero e a duração.
- `before` usa dois seletores diferentes.
- `staysInFrame` exige inspeção visual de crop, não apenas existência do seletor.

## Timeline estática seekable

```js
const tl = gsap.timeline({ paused: true });
tl.fromTo("#headline", { opacity: 0, y: 24 }, {
  opacity: 1, y: 0, duration: 0.8, ease: "power3.out"
}, 0);
tl.seek(0);
window.__timelines = window.__timelines || {};
window.__timelines["composition-id"] = tl;
```

O verificador exige timeline pausada, `seek(...)` e registro em `window.__timelines`. Isso é uma análise estática; não executa GSAP.

## Verificação visual

- Buscar `t=0`, um ponto intermediário e `t=duration`.
- Confirmar que o estado final permanece legível até o corte.
- Conferir que `slow-zoom` não corta texto, rosto ou elemento essencial.
- Medir contraste e tamanho na resolução final.
- Registrar frames e resultado com revisor/data; não inferir aprovação comercial.

## VIDEO CLEAN

O motion pode animar textos gráficos editoriais, mas não pode criar áudio ou legendas narrativas queimadas. A narração permanece em TXT separado.
