import assert from "node:assert/strict";
import { createHash } from "node:crypto";
import { existsSync, readFileSync } from "node:fs";
import { resolve } from "node:path";
import { fileURLToPath } from "node:url";
import vm from "node:vm";
import { parseHTML } from "linkedom";

const HF_ROOT = fileURLToPath(new URL("../", import.meta.url));
const COMPONENTS = "compositions/components/";
const MARCA = "compositions/marca-salao/";
const REEL = `${MARCA}reel-v4/`;
const GSAP_FILE = `${MARCA}vendor/gsap.min.js`;
// O blob versionado usa LF (c3a03a...) e o checkout Windows usa CRLF
// (4408f4...). Os dois representam o mesmo vendor fixado.
const GSAP_SHA256 = [
  "4408f4ab8934650f768d140eff159cc29df34a710d731e7e34baa64d506504fc",
  "c3a03a345e45bc954cd48c43f11572891f5dca7a5d99348d5bc14753a728618c",
];
const gsapSource = readFileSync(resolve(HF_ROOT, GSAP_FILE), "utf8");

let passed = 0;
let limitations = 0;

function read(relativePath) {
  return readFileSync(resolve(HF_ROOT, relativePath), "utf8");
}

function sha256(content) {
  return createHash("sha256").update(content).digest("hex");
}

function pass(name, detail) {
  passed += 1;
  console.log(`PASS ${name} — ${detail}`);
}

function limitation(name, detail) {
  limitations += 1;
  console.log(`LIMITATION ${name} — ${detail}`);
}

function remoteReferences(text) {
  const matches = text.match(/(?:https?:)?\/\/[^\s"'<>`)]+/g) || [];
  return [...new Set(matches)]
    .filter((value) => !/^https?:\/\/www\.w3\.org\//.test(value))
    .sort();
}

/*
 * LinkeDOM deliberately has no layout engine and its CSSStyleDeclaration does
 * not advertise CSS capabilities through `in`. GSAP needs those capability
 * checks plus a computed-style surface. This shim supplies only that surface;
 * it does not fabricate animation results. All markup, CSS and inline JS under
 * test still come from the real project files, and GSAP computes every tween.
 */
function installDomShims(window, document) {
  const styleCache = new WeakMap();
  const defaults = {
    transform: "none",
    transformOrigin: "50% 50%",
    opacity: "1",
    display: "block",
    visibility: "visible",
    position: "static",
    left: "0px",
    top: "0px",
    width: "0px",
    height: "0px",
  };

  function styleFor(element) {
    if (!element || !element.style) return null;
    if (styleCache.has(element)) return styleCache.get(element);
    const raw = element.style;
    const proxy = new Proxy(raw, {
      has(target, property) {
        return typeof property === "string" ? true : Reflect.has(target, property);
      },
      get(target, property) {
        const value = Reflect.get(target, property, target);
        if (typeof value === "function") return value.bind(target);
        if (value == null || value === "") return defaults[property] ?? "";
        return value;
      },
    });
    Object.defineProperty(element, "style", {
      configurable: true,
      get: () => proxy,
    });
    styleCache.set(element, proxy);
    return proxy;
  }

  for (const method of ["createElement", "createElementNS"]) {
    const original = document[method].bind(document);
    document[method] = (...args) => {
      const element = original(...args);
      styleFor(element);
      return element;
    };
  }

  function patchExisting() {
    for (const element of document.querySelectorAll("*")) styleFor(element);
  }

  patchExisting();
  window.getComputedStyle = (element) => styleFor(element) || element.style;
  // Every timeline in this proof is paused. A no-op rAF prevents GSAP from
  // starting a host ticker while preserving deterministic seek behaviour.
  window.requestAnimationFrame = () => 0;
  window.cancelAnimationFrame = () => {};

  let networkAttempts = 0;
  const denyNetwork = () => {
    networkAttempts += 1;
    throw new Error("network access is forbidden in the registry proof");
  };
  window.fetch = denyNetwork;
  window.XMLHttpRequest = class {
    open() {
      denyNetwork();
    }
  };

  return { patchExisting, networkAttempts: () => networkAttempts };
}

function appendMarkup(document, markup) {
  const parsed = parseHTML(`<!doctype html><html><body>${markup}</body></html>`);
  for (const node of [...parsed.document.body.childNodes]) {
    document.body.appendChild(document.importNode(node, true));
  }
}

function removeRemoteScripts(document) {
  for (const script of [...document.querySelectorAll("script[src]")]) {
    if (remoteReferences(script.getAttribute("src") || "").length) script.remove();
  }
}

function createEnvironment(source, variables = {}, options = {}) {
  const wrappedSource = /<html[\s>]/i.test(source)
    ? source
    : `<!doctype html><html><head></head><body>${source}</body></html>`;
  const sourceDocument = parseHTML(wrappedSource).document;
  // GSAP caches CSS capability probes on its host document. A clean LinkeDOM
  // host plus imported real nodes avoids parser-created style declarations
  // hiding those capabilities; no composition markup/CSS/JS is rewritten.
  const parsedHost = parseHTML("<!doctype html><html><head></head><body></body></html>");
  const document = parsedHost.document;
  const hostWindow = parsedHost.window;
  for (const attribute of Array.from(sourceDocument.documentElement.attributes)) {
    document.documentElement.setAttribute(attribute.name, attribute.value);
  }
  const shims = installDomShims(hostWindow, document);
  for (const node of [...sourceDocument.childNodes]) {
    if (node === sourceDocument.documentElement) {
      for (const headNode of [...sourceDocument.head.childNodes]) {
        document.head.appendChild(document.importNode(headNode, true));
      }
      for (const bodyNode of [...sourceDocument.body.childNodes]) {
        document.body.appendChild(document.importNode(bodyNode, true));
      }
    } else if (node.nodeType !== 10) {
      // LinkeDOM keeps doctype-less registry snippets as document-level nodes.
      document.body.appendChild(document.importNode(node, true));
    }
  }
  shims.patchExisting();

  // Remote registry script tags are not fetched or executed. The proof injects
  // the pinned local GSAP bundle below. Local script tags are likewise skipped
  // to avoid loading the same bundle twice.
  removeRemoteScripts(document);

  // LinkeDOM windows share assigned globals through a common prototype. Give
  // each proof case a null-prototype browser window so GSAP instances and
  // __timelines cannot leak between cases.
  const window = Object.create(null);
  Object.assign(window, {
    document,
    navigator: hostWindow.navigator,
    getComputedStyle: hostWindow.getComputedStyle,
    requestAnimationFrame: hostWindow.requestAnimationFrame,
    cancelAnimationFrame: hostWindow.cancelAnimationFrame,
    fetch: hostWindow.fetch,
    XMLHttpRequest: hostWindow.XMLHttpRequest,
    setTimeout,
    clearTimeout,
    setInterval,
    clearInterval,
    console,
  });
  window.window = window;
  window.self = window;

  if (options.imageStub) {
    window.Image = class {
      constructor() {
        this.naturalWidth = 640;
        this.naturalHeight = 640;
        this._src = "";
      }
      set src(value) {
        this._src = value;
      }
      get src() {
        return this._src;
      }
      async decode() {}
    };
  }

  for (const slot of options.slots || []) {
    const parsed = parseHTML(
      `<!doctype html><html><body><template data-slot="${slot.name}">${slot.markup}</template></body></html>`,
    );
    const template = parsed.document.querySelector("template");
    document.body.appendChild(document.importNode(template, true));
  }

  window.__hyperframes = { getVariables: () => variables };
  // HyperFrames creates this host registry before evaluating compositions.
  window.__timelines = {};
  const sandbox = {
    window,
    document,
    navigator: window.navigator,
    getComputedStyle: window.getComputedStyle,
    requestAnimationFrame: window.requestAnimationFrame,
    cancelAnimationFrame: window.cancelAnimationFrame,
    fetch: window.fetch,
    XMLHttpRequest: window.XMLHttpRequest,
    setTimeout,
    clearTimeout,
    setInterval,
    clearInterval,
    console,
    __hyperframes: window.__hyperframes,
  };
  if (window.Image) sandbox.Image = window.Image;
  sandbox.self = sandbox;
  sandbox.globalThis = sandbox;
  const context = vm.createContext(sandbox);
  vm.runInContext(gsapSource, context, { filename: "vendor/gsap.min.js" });
  sandbox.gsap = window.gsap;

  return {
    window,
    document,
    context,
    variables,
    ...shims,
    runScripts() {
      for (const script of document.querySelectorAll("script:not([src])")) {
        vm.runInContext(script.textContent, context, { filename: "composition-inline.js" });
      }
      return this;
    },
  };
}

function mountFragment(relativePath, variables = {}, markup = "") {
  const environment = createEnvironment(read(relativePath), variables);
  if (markup) {
    appendMarkup(environment.document, markup);
    environment.patchExisting();
  }
  return environment.runScripts();
}

function mountTemplate(relativePath, variables = {}, options = {}) {
  const environment = createEnvironment("", variables, options);
  const sourceDocument = parseHTML(read(relativePath)).document;
  const template = sourceDocument.querySelector("template:not([data-slot])");
  assert.ok(template, `template ausente em ${relativePath}`);
  environment.document.body.appendChild(environment.document.importNode(template.content, true));
  removeRemoteScripts(environment.document);
  environment.patchExisting();
  return environment.runScripts();
}

function mountFull(relativePath, variables = {}, options = {}) {
  return createEnvironment(read(relativePath), variables, options).runScripts();
}

function assertOffline(environment, label) {
  assert.equal(environment.networkAttempts(), 0, `${label}: houve tentativa de rede`);
  assert.deepEqual(
    remoteReferences(environment.document.documentElement.outerHTML),
    [],
    `${label}: o payload executado contém referência remota`,
  );
}

function timeline(environment, key, expectedDuration) {
  const value = environment.window.__timelines?.[key];
  assert.ok(value && typeof value.seek === "function", `${key}: timeline GSAP seekable ausente`);
  assert.equal(value.paused(), true, `${key}: timeline deveria estar pausada`);
  assert.ok(
    Math.abs(value.duration() - expectedDuration) < 1e-6,
    `${key}: duração ${value.duration()} != ${expectedDuration}`,
  );
  return value;
}

function styleValue(element, property) {
  return element.style.getPropertyValue(property) ?? "";
}

function typewriterRecipe(environment, selector = ".hf-catalog-typewriter", startTime = 0) {
  const { gsap } = environment.window;
  const tl = gsap.timeline({ paused: true });
  tl.fromTo(
    selector,
    { "--hf-type-progress": 0 },
    { "--hf-type-progress": 1, duration: 1.2, ease: "steps(28)" },
    startTime,
  );
  tl.to(
    `${selector} i`,
    { "--hf-caret-opacity": 0.2, duration: 0.24, repeat: 7, yoyo: true, ease: "none" },
    startTime + 0.2,
  );
  return tl;
}

function proveProvenance() {
  const packageJson = JSON.parse(read("package.json"));
  const packageLock = JSON.parse(read("package-lock.json"));
  const hyperframesPackage = JSON.parse(read("node_modules/hyperframes/package.json"));
  const linkedomPackage = JSON.parse(read("node_modules/linkedom/package.json"));

  assert.equal(packageJson.dependencies.hyperframes, "0.10.70");
  assert.equal(packageJson.dependencies["@hyperframes/producer"], "0.10.70");
  assert.equal(packageLock.packages["node_modules/hyperframes"].version, "0.10.70");
  assert.equal(packageLock.packages["node_modules/@hyperframes/producer"].version, "0.10.70");
  assert.equal(hyperframesPackage.version, "0.10.70");
  assert.equal(hyperframesPackage.license, "Apache-2.0");
  assert.equal(linkedomPackage.version, packageLock.packages["node_modules/linkedom"].version);
  assert.equal(linkedomPackage.license, "ISC");
  assert.ok(GSAP_SHA256.includes(sha256(gsapSource)), 'GSAP vendor fora dos hashes fixados');
  const gsapExecutableUrls = remoteReferences(
    gsapSource.replace(/\/\*[\s\S]*?\*\//g, ""),
  );
  assert.ok(
    gsapExecutableUrls.every((value) => value === "https://gsap.com"),
    `GSAP contém URL executável inesperada: ${gsapExecutableUrls.join(", ")}`,
  );

  const registryLock = JSON.parse(read("hyperframes.lock.json"));
  const localOnlyAssets = Object.keys(registryLock).filter((relativePath) => relativePath.startsWith("assets/"));
  const missingLocalAssets = [];
  const verifiedEntries = [];
  for (const [relativePath, expectedHash] of Object.entries(registryLock)) {
    const absolutePath = resolve(HF_ROOT, relativePath);
    if (!existsSync(absolutePath)) {
      if (!relativePath.startsWith("assets/")) {
        throw new Error(`arquivo versionado ausente: ${relativePath}`);
      }
      missingLocalAssets.push(relativePath);
      continue;
    }
    assert.equal(
      sha256(readFileSync(absolutePath)),
      expectedHash,
      `hash divergente: ${relativePath}`,
    );
    verifiedEntries.push(relativePath);
  }

  const rootCarousel = read("compositions/carousel-circle-4.html");
  const brandCarousel = read(`${MARCA}carousel-circle-4.html`);
  assert.equal(sha256(rootCarousel), registryLock["compositions/carousel-circle-4.html"]);
  assert.equal(sha256(brandCarousel), sha256(rootCarousel));

  pass(
    "provenance and lock",
    `HyperFrames/producer 0.10.70; GSAP 3.15.0 SHA-256 verified; ${verifiedEntries.length} available lock entries verified; ${localOnlyAssets.length} asset entries reserved for local-only provenance; linkedom ${linkedomPackage.version} already locked`,
  );
  limitation(
    "registry assets are local-only",
    `${localOnlyAssets.length} asset hashes are recorded but the files are not versioned or packaged pending per-item provenance/license; ${missingLocalAssets.length} absent in this checkout`,
  );
}

function auditRawRegistrySources() {
  const files = [
    "push-in",
    "typewriter",
    "ui-focus-zoom",
    "fade-through",
    "curtain-reveal",
    "inline-highlight",
    "match-cut",
    "hw-callout-circle",
    "logo-sting",
  ].map((name) => `${COMPONENTS}${name}.html`);
  files.push("compositions/carousel-circle-4.html", "compositions/ai-chat-reveal.html");

  const withRemoteReferences = files.filter((file) => remoteReferences(read(file)).length);
  for (const file of withRemoteReferences) {
    assert.ok(
      remoteReferences(read(file)).every((value) => value.includes("gsap@3.14.2")),
      `${file}: referência remota inesperada`,
    );
  }
  pass(
    "raw registry source audit",
    `${withRemoteReferences.length}/${files.length} raw files still declare CDN GSAP 3.14.2; those tags are excluded and local GSAP 3.15.0 is injected for offline execution`,
  );
}

function proveTypewriter() {
  const file = `${COMPONENTS}typewriter.html`;
  const source = read(file);
  for (const token of [
    'class="hf-catalog-typewriter"',
    ".hf-catalog-typewriter span",
    "max-width: calc(var(--hf-type-progress, 1) * 100%)",
    "window.__hyperframes",
    "'--hf-type-progress': 1",
    'ease: \'steps(28)\'',
  ]) {
    assert.ok(source.includes(token), `typewriter: token ausente: ${token}`);
  }

  const first = mountFragment(file, { text: "Marca Salão", tone: "paper", caret: "block" });
  const firstRoot = first.document.querySelector(".hf-catalog-typewriter");
  assert.equal(firstRoot.querySelector("span").textContent, "Marca Salão");
  assert.equal(styleValue(firstRoot, "--hf-type-color"), "#fafafa");
  assert.equal(styleValue(firstRoot, "--hf-caret-width"), "22px");
  assert.equal(styleValue(firstRoot, "--hf-caret-display"), "block");

  const tl = typewriterRecipe(first);
  tl.seek(0);
  const atZero = styleValue(firstRoot, "--hf-type-progress");
  tl.seek(0.6);
  const atMiddle = styleValue(firstRoot, "--hf-type-progress");
  assert.notEqual(atZero, atMiddle);
  tl.seek(0);
  tl.seek(0.6);
  assert.equal(styleValue(firstRoot, "--hf-type-progress"), atMiddle);

  const second = mountFragment(file, { text: "Outro texto", tone: "accent", caret: "none" });
  const secondRoot = second.document.querySelector(".hf-catalog-typewriter");
  assert.equal(secondRoot.querySelector("span").textContent, "Outro texto");
  assert.equal(styleValue(secondRoot, "--hf-type-color"), "var(--brand, #34d399)");
  assert.equal(styleValue(secondRoot, "--hf-caret-display"), "none");
  assertOffline(first, "typewriter A");
  assertOffline(second, "typewriter B");
  pass(
    "typewriter component",
    `real markup/CSS/variable JS executed; text/tone/caret change output; recipe seek ${atZero} -> ${atMiddle} -> ${atMiddle}`,
  );
}

function proveInlineHighlight() {
  const file = `${COMPONENTS}inline-highlight.html`;
  const source = read(file);
  assert.ok(source.includes(".hf-inline-highlight::after"));
  assert.ok(source.includes("transform: scaleX(var(--hf-highlight-scale))"));
  assert.ok(source.includes('"--hf-highlight-scale": 1'));

  const markup = '<span class="hf-inline-highlight">Marca Salão</span>';
  const first = mountFragment(file, { tint: "green", thickness: "thick", origin: "right" }, markup);
  const firstRoot = first.document.documentElement;
  assert.equal(styleValue(firstRoot, "--hf-highlight-color"), "var(--brand, #34d399)");
  assert.equal(styleValue(firstRoot, "--hf-highlight-height"), "0.62em");
  assert.equal(styleValue(firstRoot, "--hf-highlight-origin"), "right center");

  const tl = first.window.gsap.timeline({ paused: true });
  tl.to(
    ".hf-inline-highlight",
    { "--hf-highlight-scale": 1, duration: 0.55, ease: "power2.out", stagger: 0.12 },
    0,
  );
  tl.seek(0.3);
  const progress = styleValue(first.document.querySelector(".hf-inline-highlight"), "--hf-highlight-scale");
  assert.ok(Number(progress) > 0 && Number(progress) < 1);

  const second = mountFragment(file, { tint: "blue", thickness: "thin", origin: "center" }, markup);
  const secondRoot = second.document.documentElement;
  assert.equal(styleValue(secondRoot, "--hf-highlight-color"), "var(--accent, #38bdf8)");
  assert.equal(styleValue(secondRoot, "--hf-highlight-height"), "0.22em");
  assert.equal(styleValue(secondRoot, "--hf-highlight-origin"), "center");
  assertOffline(first, "inline-highlight A");
  assertOffline(second, "inline-highlight B");
  pass(
    "inline-highlight component",
    `real variable JS and CSS contract executed; tint/thickness/origin change output; recipe scale=${progress}`,
  );
}

function proveFadeThrough() {
  const file = `${COMPONENTS}fade-through.html`;
  const source = read(file);
  assert.ok(source.includes(".hf-fade-through-out"));
  assert.ok(source.includes(".hf-fade-through-in"));
  assert.ok(source.includes(".hf-fade-through-wash"));

  const markup = [
    '<div class="hf-fade-through-out">saída</div>',
    '<div class="hf-fade-through-in">entrada</div>',
  ].join("");
  const first = mountFragment(file, { wash: "ink", strength: 0.3, shape: "bloom" }, markup);
  const firstWash = first.document.querySelector(".hf-fade-through-wash");
  assert.ok(styleValue(firstWash, "--hf-fade-through-paint").startsWith("radial-gradient"));
  assert.equal(styleValue(firstWash, "--hf-fade-through-strength"), "0.3");

  const tl = first.window.gsap.timeline({ paused: true });
  tl.to(".hf-fade-through-out", { opacity: 0, duration: 0.45, ease: "power2.inOut" }, 0);
  tl.to(".hf-fade-through-wash", { opacity: 1, duration: 0.35, ease: "power2.inOut" }, 0);
  tl.to(".hf-fade-through-wash", { opacity: 0, duration: 0.45, ease: "power2.inOut" }, 0.35);
  tl.to(".hf-fade-through-in", { opacity: 1, duration: 0.55, ease: "power2.out" }, 0.35);
  tl.seek(0.35);
  assert.equal(Number(styleValue(firstWash, "opacity")), 1);
  tl.seek(0.9);
  assert.equal(Number(styleValue(first.document.querySelector(".hf-fade-through-in"), "opacity")), 1);
  tl.seek(0);
  tl.seek(0.35);
  assert.equal(Number(styleValue(firstWash, "opacity")), 1);

  const second = mountFragment(file, { wash: "accent", strength: 1, shape: "flat" }, markup);
  const secondWash = second.document.querySelector(".hf-fade-through-wash");
  assert.equal(styleValue(secondWash, "--hf-fade-through-paint"), "var(--accent, #38bdf8)");
  assert.equal(styleValue(secondWash, "--hf-fade-through-strength"), "1");
  assertOffline(first, "fade-through A");
  assertOffline(second, "fade-through B");
  pass(
    "fade-through component",
    "real variable JS executed; wash/strength/shape change output; outgoing/wash/incoming recipe is seekable and reversible",
  );
}

function provePushIn() {
  const file = `${COMPONENTS}push-in.html`;
  const source = read(file);
  assert.ok(source.includes(".pi-camera"));
  assert.ok(source.includes('window.__timelines["push-in"]'));

  const subtle = mountTemplate(file, { text: "Suave", intensity: "subtle" });
  const bold = mountTemplate(file, { text: "Forte", intensity: "bold" });
  const subtleTl = timeline(subtle, "push-in", 4);
  const boldTl = timeline(bold, "push-in", 4);
  subtleTl.seek(3.4);
  boldTl.seek(3.4);
  const subtleScale = Number(subtle.window.gsap.getProperty(subtle.document.querySelector(".pi-camera"), "scale"));
  const boldScale = Number(bold.window.gsap.getProperty(bold.document.querySelector(".pi-camera"), "scale"));
  assert.ok(
    Math.abs(subtleScale - 1.08) < 1e-6,
    `push-in subtle: scale ${subtleScale}, transform ${subtle.document.querySelector(".pi-camera").style.transform}`,
  );
  assert.ok(
    Math.abs(boldScale - 1.18) < 1e-6,
    `push-in bold: scale ${boldScale}, transform ${bold.document.querySelector(".pi-camera").style.transform}`,
  );
  assert.equal(subtle.document.querySelector(".pi-headline").textContent, "Suave");
  assert.equal(bold.document.querySelector(".pi-headline").textContent, "Forte");

  const before = subtle.document.querySelector(".pi-camera").style.transform;
  subtleTl.seek(0);
  subtleTl.seek(3.4);
  assert.equal(subtle.document.querySelector(".pi-camera").style.transform, before);
  assertOffline(subtle, "push-in subtle");
  assertOffline(bold, "push-in bold");
  pass(
    "push-in standalone runtime",
    `real template/CSS/JS executed; intensity changes final scale ${subtleScale} -> ${boldScale}; timeline seek/retrocesso deterministic`,
  );
}

function proveUiFocusZoom() {
  const file = `${COMPONENTS}ui-focus-zoom.html`;
  const source = read(file);
  for (const token of [".ufz-world", ".ufz-halo", 'data-slot="ui-focus-zoom-screen"', "applyCamera"]) {
    assert.ok(source.includes(token), `ui-focus-zoom: token ausente: ${token}`);
  }
  assert.ok(!source.includes(".hf-focus-ring"), "ui-focus-zoom não deve ser confundido com hf-focus-ring");

  const slots = [
    {
      name: "ui-focus-zoom-screen",
      markup: '<img id="proof-screen" src="assets/hook-hero-safe.jpg" alt="slot de prova" />',
    },
  ];
  const first = mountTemplate(
    file,
    { anchor_x: 64, anchor_y: 36, zoom: 1.6, accent: "green", halo: "show", exit: "none" },
    { slots },
  );
  const second = mountTemplate(
    file,
    { anchor_x: 20, anchor_y: 25, zoom: 2.4, accent: "violet", halo: "hide", exit: "none" },
  );
  const firstTl = timeline(first, "ui-focus-zoom", 4.15);
  const secondTl = timeline(second, "ui-focus-zoom", 4.15);
  assert.ok(first.document.querySelector(".ufz-surface #proof-screen"), "slot não foi montado");
  assert.equal(first.document.querySelector(".ufz-skel"), null, "skeleton deveria dar lugar ao slot");
  assert.equal(second.document.querySelector(".ufz-halo"), null, "halo=hide deveria remover o halo");

  firstTl.seek(4.15, false);
  secondTl.seek(4.15, false);
  const firstWorld = first.document.querySelector(".ufz-world");
  const secondWorld = second.document.querySelector(".ufz-world");
  assert.notEqual(firstWorld.style.transform, secondWorld.style.transform);
  assert.notEqual(
    styleValue(first.document.querySelector("#root"), "--ufz-accent"),
    styleValue(second.document.querySelector("#root"), "--ufz-accent"),
  );
  const before = firstWorld.style.transform;
  firstTl.seek(0, false);
  firstTl.seek(4.15, false);
  assert.equal(firstWorld.style.transform, before);
  assertOffline(first, "ui-focus-zoom A");
  assertOffline(second, "ui-focus-zoom B");
  pass(
    "ui-focus-zoom standalone runtime",
    "real template/slot/CSS/JS executed; zoom/anchor/accent/halo change output; camera transform is seekable and reversible",
  );
  limitation(
    "ui-focus-zoom timeline envelope",
    "composition declares 4.5s, but the registered GSAP timeline lasts 4.15s because the final 0.35s stillness is not represented by a tween",
  );
}

function proveLogoSting() {
  const file = `${COMPONENTS}logo-sting.html`;
  const source = read(file);
  assert.ok(source.includes(".ls-ring"));
  assert.ok(source.includes(".ls-flash"));

  const first = mountTemplate(file, { wordmark: "MARCA SALÃO", accent: "green" });
  const second = mountTemplate(file, { wordmark: "HYPERFRAMES", accent: "violet" });
  const firstTl = timeline(first, "logo-sting", 0.95);
  timeline(second, "logo-sting", 0.95);
  assert.equal(first.document.querySelector(".ls-wordmark").textContent, "MARCA SALÃO");
  assert.equal(second.document.querySelector(".ls-wordmark").textContent, "HYPERFRAMES");
  assert.notEqual(
    styleValue(first.document.querySelector("#root"), "--ls-accent"),
    styleValue(second.document.querySelector("#root"), "--ls-accent"),
  );

  firstTl.seek(0.55);
  assert.equal(Number(styleValue(first.document.querySelector(".ls-flash"), "opacity")), 1);
  assert.ok(Number(styleValue(first.document.querySelector(".ls-ring"), "opacity")) > 0);
  firstTl.seek(0.6);
  assert.equal(Number(styleValue(first.document.querySelector(".ls-flash"), "opacity")), 0);
  firstTl.seek(1.2);
  const held = first.document.querySelector(".ls-wordmark").style.transform;
  firstTl.seek(0);
  firstTl.seek(1.2);
  assert.equal(first.document.querySelector(".ls-wordmark").style.transform, held);
  assertOffline(first, "logo-sting A");
  assertOffline(second, "logo-sting B");
  pass(
    "logo-sting standalone runtime",
    "real template/CSS/JS executed; wordmark/accent change output; impact flash and still hold are seekable",
  );
  limitation(
    "logo-sting timeline envelope",
    "composition declares 2.2s, but the registered GSAP timeline lasts 0.95s because the final HOLD is represented only by labels and remains still",
  );
}

function proveCanonicalReelHook() {
  const hookFile = `${REEL}compositions/hook-v4.html`;
  const hookSource = read(hookFile);
  const typewriterSource = read(`${COMPONENTS}typewriter.html`);
  const highlightSource = read(`${COMPONENTS}inline-highlight.html`);

  for (const token of [
    'class="hk-kicker hf-catalog-typewriter"',
    "max-width: calc(var(--hf-type-progress, 1) * 100%)",
    '"--hf-type-progress": 1',
    '"--hf-caret-opacity": .18',
    'class="hk-line hk-highlight hf-inline-highlight"',
    '"--hf-highlight-scale": 1',
  ]) {
    assert.ok(hookSource.includes(token), `hook-v4: contrato ausente: ${token}`);
  }
  assert.ok(typewriterSource.includes('class="hf-catalog-typewriter"'));
  assert.ok(highlightSource.includes(".hf-inline-highlight::after"));
  assert.ok(!hookSource.includes(".hf-inline-highlight::after"));
  assert.ok(!hookSource.includes("--hf-highlight-color"));

  const environment = mountTemplate(hookFile);
  const tl = timeline(environment, "ms-v4-hook", 3.8);
  const typewriter = environment.document.querySelector("#hk-typewriter");
  const highlight = environment.document.querySelector("#hk-line-b");

  tl.seek(0.1);
  assert.equal(Number(styleValue(typewriter, "--hf-type-progress")), 0);
  assert.equal(Number(styleValue(highlight, "--hf-highlight-scale")), 0);
  tl.seek(1.6);
  assert.equal(Number(styleValue(typewriter, "--hf-type-progress")), 1);
  const midHighlight = Number(styleValue(highlight, "--hf-highlight-scale"));
  assert.ok(midHighlight > 0 && midHighlight < 1);
  tl.seek(2.2);
  assert.equal(Number(styleValue(highlight, "--hf-highlight-scale")), 1);

  const snapshot = () => [
    styleValue(typewriter, "--hf-type-progress"),
    styleValue(highlight, "--hf-highlight-scale"),
    environment.document.querySelector("#hk-camera").style.transform,
    styleValue(environment.document.querySelector("#hk-window"), "opacity"),
  ];
  const atEnd = snapshot();
  tl.seek(0);
  tl.seek(2.2);
  assert.deepEqual(snapshot(), atEnd);
  assertOffline(environment, "reel-v4 hook");

  const reelFiles = [
    `${REEL}index.html`,
    `${REEL}compositions/hook-v4.html`,
    `${REEL}compositions/agenda-v4.html`,
    `${REEL}compositions/horarios-v4.html`,
    `${REEL}compositions/agendamentos-v4.html`,
    `${REEL}compositions/cta-v4.html`,
  ];
  for (const file of reelFiles) assert.deepEqual(remoteReferences(read(file)), [], file);
  const reelIndex = read(`${REEL}index.html`);
  assert.ok(reelIndex.includes('data-composition-src="compositions/hook-v4.html"'));
  assert.ok(
    GSAP_SHA256.includes(sha256(read(`${REEL}vendor/gsap.min.js`))),
    "Reel v4 deveria usar o mesmo GSAP local fixado",
  );

  pass(
    "canonical reel-v4 hook consumption",
    "hook is mounted by reel-v4/index.html; typewriter markup/CSS/recipe and highlight scale contract execute in the declared 4s composition",
  );
  limitation(
    "ms-v4-hook timeline envelope",
    "hook declares 4s, but the registered GSAP timeline lasts 3.8s because the final 0.2s stillness has no tween",
  );
  limitation(
    "typewriter adaptation",
    "hook-v4 copies/adapts the snippet (steps(29), fixed copy) and does not execute the registry getVariables script or mount typewriter.html directly",
  );
  limitation(
    "inline-highlight partial integration",
    "hook-v4 keeps class + --hf-highlight-scale but replaces the registry ::after marker with .hk-highlight background-size CSS",
  );
}

function proveRegistryProofLimitations() {
  const file = `${MARCA}registry-proof.html`;
  const source = read(file);
  const uiFocusSource = read(`${COMPONENTS}ui-focus-zoom.html`);
  for (const token of [
    ".hf-catalog-typewriter",
    "max-width: calc(var(--hf-type-progress, 1) * 100%)",
    "'--hf-type-progress': 1",
    "duration: 1.2",
    'ease: \'steps(28)\'',
  ]) {
    assert.ok(source.includes(token), `registry-proof: correspondência typewriter ausente: ${token}`);
  }
  assert.ok(!source.includes("getVariables"), "registry-proof não executa o script de variáveis");
  assert.ok(source.includes(".hf-focus-ring"));
  assert.ok(!uiFocusSource.includes(".hf-focus-ring"));
  assert.ok(uiFocusSource.includes(".ufz-world"));

  const environment = mountFull(file);
  const tl = timeline(environment, "registry-proof", 2.12);
  const typewriter = environment.document.querySelector("#tw");
  const ring = environment.document.querySelector("#focusRing");
  tl.seek(0.5);
  const before = ring.style.transform;
  tl.seek(1.6);
  assert.equal(Number(styleValue(typewriter, "--hf-type-progress")), 1);
  assert.notEqual(ring.style.transform, before);
  assertOffline(environment, "registry-proof");
  pass(
    "registry-proof correspondence",
    "typewriter markup/CSS/recipe matches the snippet and executes offline; the file is a manual collage, not a registry mount",
  );
  limitation(
    "registry-proof timeline envelope",
    "composition declares 4s, but the manual collage timeline lasts 2.12s; the remaining stillness is not represented by a tween",
  );
  limitation(
    "registry-proof focus claim",
    ".hf-focus-ring is not present in ui-focus-zoom.html; the real component uses .ufz-* camera/world/halo/slot markup, so the ring is not evidence of ui-focus-zoom integration",
  );
}

async function waitForTimeline(environment, key) {
  for (let attempt = 0; attempt < 50; attempt += 1) {
    const value = environment.window.__timelines?.[key];
    // GSAP timelines are thenable. Wrap the value so async return does not
    // assimilate a paused timeline into a never-settling playback promise.
    if (value) return { value };
    await new Promise((resolveImmediate) => setImmediate(resolveImmediate));
  }
  assert.fail(`timeline assíncrona ausente: ${key}`);
}

async function proveCarouselBlock() {
  const file = `${MARCA}carousel-circle-4.html`;
  const source = read(file);
  assert.ok(source.includes("hyperframes-registry-item: carousel-circle-4"));

  const normal = mountFull(file, {}, { imageStub: true });
  const fast = mountFull(file, { image1: "assets/carousel-images/artist-tool.jpg", speed: 2, background: "#123456" }, { imageStub: true });
  const { value: normalTl } = await waitForTimeline(normal, "carousel-circle-4");
  const { value: fastTl } = await waitForTimeline(fast, "carousel-circle-4");
  timeline(normal, "carousel-circle-4", 6);
  timeline(fast, "carousel-circle-4", 6);

  assert.equal(vm.runInContext("DATA.n", normal.context), 12);
  assert.equal(vm.runInContext("DATA.cards.length", normal.context), 12);
  assert.equal(vm.runInContext("DATA.registry.imageVars.length", normal.context), 12);
  assert.equal(vm.runInContext("DATA.path.vertices.length", normal.context), 4);
  assert.equal(vm.runInContext("DATA.comp.duration", normal.context), 6);
  assert.equal(normal.document.querySelectorAll(".card").length, 12);
  assert.equal(fast.document.querySelectorAll(".card").length, 12);
  assert.equal(
    fast.document.querySelector("#carousel-circle-4-card-0 img").getAttribute("src"),
    "assets/carousel-images/artist-tool.jpg",
  );

  normalTl.seek(2, false);
  fastTl.seek(2, false);
  const normalTransform = normal.document.querySelector("#carousel-circle-4-card-0").style.transform;
  const fastTransform = fast.document.querySelector("#carousel-circle-4-card-0").style.transform;
  assert.notEqual(normalTransform, fastTransform, "speed=2 deveria alterar o pose em t=2");
  normalTl.seek(0, false);
  normalTl.seek(2, false);
  assert.equal(normal.document.querySelector("#carousel-circle-4-card-0").style.transform, normalTransform);

  assert.equal(styleValue(fast.document.querySelector("#root"), "--background"), "");
  assert.ok(!source.includes("V.background"), "background declarado não é lido pelo runtime");
  assertOffline(normal, "carousel-circle-4 normal");
  assertOffline(fast, "carousel-circle-4 fast");
  pass(
    "carousel-circle-4 block runtime",
    "real block creates 12 image cards on a closed 4-vertex Bezier path; 6s paused timeline; image1 and speed change output; seek is reversible",
  );
  limitation(
    "carousel background variable",
    "background is declared but the block runtime never reads V.background; it keeps the static look.background/#ededef ground",
  );

  const wrapperFile = `${MARCA}carrossel-4-cards.html`;
  const wrapperSource = read(wrapperFile);
  assert.ok(wrapperSource.includes('data-composition-src="carousel-circle-4.html"'));
  assert.ok(wrapperSource.includes('data-duration="12"'));
  for (let card = 1; card <= 4; card += 1) {
    assert.ok(!wrapperSource.includes(`card-${card}.html`), `wrapper não monta card-${card}.html`);
  }
  const wrapper = mountFull(wrapperFile, { headline: "Prova" });
  const wrapperTimeline = wrapper.window.__timelines["carrossel-4-cards"];
  assert.equal(typeof wrapperTimeline?.seek, "undefined", "wrapper registra objeto descritivo, não timeline GSAP");
  assert.equal(wrapper.document.querySelector("#headlineEl").textContent, "Prova");
  assertOffline(wrapper, "carrossel-4-cards wrapper");
  pass(
    "carousel consumer wiring",
    "carrossel-4-cards.html mounts carousel-circle-4.html through data-composition-src; card-1..4.html are not mounted",
  );
  limitation(
    "carousel wrapper contract",
    "wrapper declares 12s and image1..image4 while the child runs 6s and expects image1..image12; wrapper __timelines entry is descriptive, not seekable",
  );
}

function proveNonConsumers() {
  const reelFiles = [
    `${REEL}index.html`,
    `${REEL}compositions/hook-v4.html`,
    `${REEL}compositions/agenda-v4.html`,
    `${REEL}compositions/horarios-v4.html`,
    `${REEL}compositions/agendamentos-v4.html`,
    `${REEL}compositions/cta-v4.html`,
  ];
  const reelSources = reelFiles.map((file) => read(file));
  const reelIndex = reelSources[0];
  const mountedSources = [...reelIndex.matchAll(/data-composition-src="([^"]+)"/g)].map(
    (match) => match[1],
  );
  assert.deepEqual(mountedSources, [
    "compositions/hook-v4.html",
    "compositions/agenda-v4.html",
    "compositions/horarios-v4.html",
    "compositions/agendamentos-v4.html",
    "compositions/cta-v4.html",
  ]);

  const nonConsumerTokens = [
    ".pi-", // push-in
    ".ufz-", // ui-focus-zoom
    ".hf-fade-through", // fade-through
    ".cvr-", // curtain-reveal
    ".mc-", // match-cut
    ".ls-", // logo-sting
    ".hw-callout", // hw-callout-circle
    ".acr-", // ai-chat-reveal
  ];
  for (const token of nonConsumerTokens) {
    for (const source of reelSources) {
      assert.ok(!source.includes(token), `Reel v4 não deveria consumir ${token}`);
    }
  }

  const agenda = reelSources[2];
  const horarios = reelSources[3];
  const cta = reelSources[5];
  assert.ok(agenda.includes(".ag-focus"));
  assert.ok(horarios.includes(".hr-focus"));

  const composeIndex = read(`${MARCA}compose-index.html`);
  assert.ok(composeIndex.includes("window.__timelines['hook'] = {"));
  assert.ok(composeIndex.includes('src="vendor/gsap.min.js"'));
  assert.equal(remoteReferences(composeIndex).length, 0);
  const cards = [1, 2, 3, 4].map((number) => read(`${MARCA}card-${number}.html`));
  for (const card of cards) assert.ok(card.includes('id="card-1-composition"'), "cards repetem o mesmo id de root");
  pass(
    "non-consumer audit",
    "Reel v4 mounts only its five scene files; push-in/ui-focus/fade/curtain/match/logo/hw-callout/ai-chat tokens are absent; compose-index is legacy; card-1..4 are independent 3s compositions",
  );
  limitation(
    "legacy and card defects",
    "compose-index uses local GSAP but remains a descriptive __timelines object rather than a seekable GSAP timeline; card-1..4 repeat id=card-1-composition and are not a four-card export from carousel-circle-4",
  );
}

async function main() {
  console.log("HF-004 registry consumption proof (offline, no render, no cache)");
  provePushIn();
  proveProvenance();
  auditRawRegistrySources();
  limitation(
    "snippet timeline recipes",
    "typewriter/inline-highlight/fade-through ship timeline recipes as comments; the proof transcribes those recipes into paused GSAP timelines while executing their real variable JS unmodified",
  );
  limitation(
    "LinkeDOM scope",
    "DOM, CSS custom properties and GSAP seeks are exercised without layout, paint, font rendering or media decode; this is not browser visual or commercial approval",
  );
  limitation(
    "vendor informational URLs",
    "the pinned GSAP bundle retains gsap.com URLs in its license header and null-target warning; network guards record zero attempts and mounted composition payloads contain no remote references",
  );
  proveTypewriter();
  proveInlineHighlight();
  proveFadeThrough();
  proveUiFocusZoom();
  proveLogoSting();
  proveCanonicalReelHook();
  proveRegistryProofLimitations();
  await proveCarouselBlock();
  proveNonConsumers();
  console.log(
    `SUMMARY ${passed} checks passed; ${limitations} limitations recorded; 0 network attempts; 0 remote references in mounted composition payloads; no visual/commercial approval claimed`,
  );
}

try {
  await main();
} catch (error) {
  const frames = (error.stack || "")
    .split("\n")
    .filter((line) => /^\s+at /.test(line))
    .slice(0, 8)
    .join("\n");
  console.error(`FAIL ${error.message}`);
  if (frames) console.error(frames);
  process.exitCode = 1;
}
