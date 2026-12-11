/**
 * Verificacao das declaracoes do projeto nativo (R4.2, Fase H — H.5).
 *
 * Duas frentes: o projeto real `pc-saas-product-showcase` (definicao e projeto
 * versionados no repositorio) precisa passar de ponta a ponta, provando que a
 * definicao de exemplo e a autoria atual estao em paridade; e projetos sinteticos
 * sob `dist/.preset-composition-tmp-*` exercitam cada codigo de falha com HTML
 * minimo, sem depender de mutacoes no projeto real.
 */
import assert from 'node:assert/strict'
import { mkdirSync, mkdtempSync, readFileSync, rmSync, writeFileSync } from 'node:fs'
import path from 'node:path'
import { fileURLToPath } from 'node:url'
import { test, after } from 'node:test'

import {
    PRESET_PINNED_ENGINE_VERSION,
    type PresetDefinition,
    type PresetMediaSlot,
    type PresetParameter,
    type PresetScene,
} from '../src/preset-contract.js'
import { PRESET_CATALOG_DIRECTORY } from '../src/preset-catalog.js'
import { verifyPresetComposition, type PresetCompositionVerifyFailureCode } from '../src/preset-composition-verify.js'
import { validatePresetDefinition } from '../src/validate-preset.js'

const REPO_ROOT = fileURLToPath(new URL('../../../', import.meta.url))
const TEMP_BASE = path.join(process.cwd(), 'dist', '.preset-composition-tmp-')
const TEMP_ROOT = mkdtempSync(TEMP_BASE)

after(() => {
    rmSync(TEMP_ROOT, { recursive: true, force: true })
})

function scene(id: string, durationMs: number): PresetScene {
    return { id, name: `Cena ${id}`, narrativeFunction: 'explanation', durationMs }
}

function textParameter(id: string, overrides: Partial<PresetParameter> = {}): PresetParameter {
    return {
        id,
        label: `Rotulo de ${id}`,
        type: 'string',
        required: true,
        editable: true,
        errorMessage: 'Texto entre 1 e 500 caracteres.',
        scene: id.split('-')[0] as string,
        maxLength: 500,
        ...overrides,
    }
}

function imageSlot(id: string, overrides: Partial<PresetMediaSlot> = {}): PresetMediaSlot {
    return {
        id,
        scene: id.split('-')[0] as string,
        purpose: `Midia de ${id}`,
        acceptedTypes: ['image'],
        recommended: { width: 1920, height: 1080 },
        aspectRatio: '16:9',
        allowedOrigins: ['screen-capture'],
        crop: 'source-framing',
        onMissing: 'block',
        required: true,
        ...overrides,
    }
}

function definitionWith(overrides: Partial<PresetDefinition> = {}): PresetDefinition {
    return {
        schemaVersion: 1,
        id: 'pc-teste-declaracao',
        version: '1.0.0',
        name: 'Preset de teste de declaracao',
        category: 'teste',
        description: 'Definicao sintetica para exercitar a verificacao de declaracoes.',
        status: 'active',
        compatibility: {
            renderer: 'hyperframes',
            minEngineVersion: PRESET_PINNED_ENGINE_VERSION,
            outputProfiles: [{ profileId: 'instagram-reels-video', revision: 1 }],
            capabilities: ['native-project-render', 'composition-variables', 'strict-variables', 'variables-file', 'still-preview'],
            duration: { minMs: 5000, maxMs: 60_000 },
        },
        composition: { tenant: 'marca-salao', project: 'pc-teste-declaracao' },
        scenes: [scene('s1', 6000)],
        parameters: [textParameter('s1-titulo')],
        mediaSlots: [],
        ...overrides,
    }
}

/** Projeto sintetico minimo: uma cena HTML com as declaracoes dadas. */
function fakeProject(name: string, files: Record<string, string>): string {
    const dir = path.join(TEMP_ROOT, name)
    mkdirSync(dir, { recursive: true })
    for (const [file, html] of Object.entries(files)) {
        mkdirSync(path.dirname(path.join(dir, file)), { recursive: true })
        writeFileSync(path.join(dir, file), html, 'utf8')
    }
    return dir
}

function htmlWithDeclarations(declarations: unknown, extraBody = ''): string {
    return `<!doctype html>
<html lang="pt-BR"><head><meta charset="utf-8"></head>
<body data-composition-variables='${JSON.stringify(declarations)}'>
<main>${extraBody}</main>
</body></html>
`
}

test('projeto real pc-saas-product-showcase passa com a definicao versionada', () => {
    const definitionInput = JSON.parse(readFileSync(path.join(REPO_ROOT, PRESET_CATALOG_DIRECTORY, 'pc-saas-product-showcase', '1.0.0.json'), 'utf8')) as unknown
    const validation = validatePresetDefinition(definitionInput)
    assert.equal(validation.ok, true, 'definicao versionada precisa validar')
    if (!validation.ok) return
    const result = verifyPresetComposition(validation.preset, { repoRoot: REPO_ROOT })
    assert.equal(result.ok, true, result.ok ? '' : result.message)
    if (!result.ok) return
    assert.equal(result.filesScanned, 6)
    assert.equal(result.declaredVariableIds.length, 28)
    assert.deepEqual(result.boundSlotIds, ['captura-principal', 'captura-recurso-a', 'captura-recurso-b', 'midia-abertura', 'selo-encerramento'])
    for (const parameter of validation.preset.parameters) {
        assert.ok(result.declaredVariableIds.includes(parameter.id), `parametro ${parameter.id} declarado`)
    }
})

test('parametro ausente das declaracoes reprova com PRESET_PARAMETER_NOT_DECLARED', () => {
    const definition = definitionWith({ parameters: [textParameter('s1-titulo'), textParameter('s1-subtitulo')] })
    const dir = fakeProject('parametro-ausente', { 'cena.html': htmlWithDeclarations([{ id: 's1-titulo', type: 'string', maxLength: 500 }]) })
    const result = verifyPresetComposition(definition, { nativeProjectDir: dir })
    assert.equal(result.ok, false)
    if (result.ok) return
    assert.equal(result.failureCode, 'PRESET_PARAMETER_NOT_DECLARED')
    assert.equal(result.subject, 's1-subtitulo')
})

test('tipo divergente entre contrato e declaracao reprova com PRESET_PARAMETER_TYPE_MISMATCH', () => {
    const definition = definitionWith({ parameters: [textParameter('s1-titulo', { type: 'number', min: 0, max: 500 })] })
    const dir = fakeProject('tipo-divergente', { 'cena.html': htmlWithDeclarations([{ id: 's1-titulo', type: 'string', maxLength: 500 }]) })
    const result = verifyPresetComposition(definition, { nativeProjectDir: dir })
    assert.equal(result.ok, false)
    if (result.ok) return
    assert.equal(result.failureCode, 'PRESET_PARAMETER_TYPE_MISMATCH')
    assert.match(result.message, /number.*string|string.*number/)
})

test('tipo color declarado no projeto reprova como incompativel com a v1', () => {
    const definition = definitionWith({ parameters: [textParameter('s1-titulo')] })
    const dir = fakeProject('tipo-color', { 'cena.html': htmlWithDeclarations([{ id: 's1-titulo', type: 'color' }]) })
    const result = verifyPresetComposition(definition, { nativeProjectDir: dir })
    assert.equal(result.ok, false)
    if (result.ok) return
    assert.equal(result.failureCode, 'PRESET_PARAMETER_TYPE_MISMATCH')
    assert.match(result.message, /color/)
})

test('orcamento da definicao maior que o declarado reprova com PRESET_PARAMETER_BUDGET_CONFLICT', () => {
    const definition = definitionWith({ parameters: [textParameter('s1-titulo', { maxLength: 30 })] })
    const dir = fakeProject('orcamento-conflito', { 'cena.html': htmlWithDeclarations([{ id: 's1-titulo', type: 'string', maxLength: 10 }]) })
    const result = verifyPresetComposition(definition, { nativeProjectDir: dir })
    assert.equal(result.ok, false)
    if (result.ok) return
    assert.equal(result.failureCode, 'PRESET_PARAMETER_BUDGET_CONFLICT')
    assert.equal(result.subject, 's1-titulo')
    assert.match(result.message, /Reduza o limite/)
})

test('slot de midia sem declaracao reprova com PRESET_SLOT_NOT_DECLARED', () => {
    const definition = definitionWith({ mediaSlots: [imageSlot('s1-midia')] })
    const dir = fakeProject('slot-ausente', { 'cena.html': htmlWithDeclarations([{ id: 's1-titulo', type: 'string', maxLength: 500 }]) })
    const result = verifyPresetComposition(definition, { nativeProjectDir: dir })
    assert.equal(result.ok, false)
    if (result.ok) return
    assert.equal(result.failureCode, 'PRESET_SLOT_NOT_DECLARED')
    assert.equal(result.subject, 's1-midia')
})

test('slot declarado com tipo nao-string reprova com PRESET_SLOT_TYPE_MISMATCH', () => {
    const definition = definitionWith({ mediaSlots: [imageSlot('s1-midia')] })
    const dir = fakeProject('slot-tipo', {
        'cena.html': htmlWithDeclarations([
            { id: 's1-titulo', type: 'string', maxLength: 500 },
            { id: 's1-midia', type: 'number' },
        ]),
    })
    const result = verifyPresetComposition(definition, { nativeProjectDir: dir })
    assert.equal(result.ok, false)
    if (result.ok) return
    assert.equal(result.failureCode, 'PRESET_SLOT_TYPE_MISMATCH')
})

test('slot declarado sem binding data-var-src reprova com PRESET_SLOT_BINDING_MISSING', () => {
    const definition = definitionWith({ mediaSlots: [imageSlot('s1-midia')] })
    const dir = fakeProject('slot-sem-binding', {
        'cena.html': htmlWithDeclarations([
            { id: 's1-titulo', type: 'string', maxLength: 500 },
            { id: 's1-midia', type: 'string' },
        ]),
    })
    const result = verifyPresetComposition(definition, { nativeProjectDir: dir })
    assert.equal(result.ok, false)
    if (result.ok) return
    assert.equal(result.failureCode, 'PRESET_SLOT_BINDING_MISSING')
    assert.equal(result.subject, 's1-midia')
})

test('slot com declaracao e binding passa', () => {
    const definition = definitionWith({ mediaSlots: [imageSlot('s1-midia')] })
    const dir = fakeProject('slot-ok', {
        'cena.html': htmlWithDeclarations(
            [
                { id: 's1-titulo', type: 'string', maxLength: 500 },
                { id: 's1-midia', type: 'string' },
            ],
            '<img data-var-src="s1-midia" alt="">',
        ),
    })
    const result = verifyPresetComposition(definition, { nativeProjectDir: dir })
    assert.equal(result.ok, true, result.ok ? '' : result.message)
    if (!result.ok) return
    assert.deepEqual(result.boundSlotIds, ['s1-midia'])
})

test('declaracao com JSON quebrado reprova com PRESET_COMPOSITION_DECLARATION_UNPARSABLE', () => {
    const definition = definitionWith()
    const dir = fakeProject('declaracao-quebrada', {
        // Apostrofo dentro do JSON single-quoted: a leitura recorta no primeiro
        // apostrofo e o JSON recortado nao fecha a string — falha, nunca sucesso.
        'cena.html': `<!doctype html><body data-composition-variables='[{"id":"s1-titulo","label":"salao d'agua"}]>`,
    })
    const result = verifyPresetComposition(definition, { nativeProjectDir: dir })
    assert.equal(result.ok, false)
    if (result.ok) return
    assert.equal(result.failureCode, 'PRESET_COMPOSITION_DECLARATION_UNPARSABLE')
    assert.equal(result.subject, 'cena.html')
})

test('mesma variavel em dois arquivos reprova com PRESET_COMPOSITION_DECLARATION_DUPLICATE', () => {
    const definition = definitionWith({ scenes: [scene('s1', 6000), scene('s2', 6000)] })
    const declaration = [{ id: 's1-titulo', type: 'string', maxLength: 500 }]
    const dir = fakeProject('declaracao-duplicada', {
        'a.html': htmlWithDeclarations(declaration),
        'b.html': htmlWithDeclarations(declaration),
    })
    const result = verifyPresetComposition(definition, { nativeProjectDir: dir })
    assert.equal(result.ok, false)
    if (result.ok) return
    assert.equal(result.failureCode, 'PRESET_COMPOSITION_DECLARATION_DUPLICATE')
    assert.equal(result.subject, 's1-titulo')
})

test('diretorio inexistente ou sem HTML reprova com PRESET_COMPOSITION_ROOT_INVALID', () => {
    const definition = definitionWith()
    const missing = verifyPresetComposition(definition, { nativeProjectDir: path.join(TEMP_ROOT, 'inexistente') })
    assert.equal(missing.ok, false)
    if (!missing.ok) assert.equal(missing.failureCode, 'PRESET_COMPOSITION_ROOT_INVALID')

    const empty = fakeProject('sem-html', { 'leia-me.txt': 'sem html aqui' })
    const emptyResult = verifyPresetComposition(definition, { nativeProjectDir: empty })
    assert.equal(emptyResult.ok, false)
    if (!emptyResult.ok) assert.equal(emptyResult.failureCode, 'PRESET_COMPOSITION_ROOT_INVALID')
})
