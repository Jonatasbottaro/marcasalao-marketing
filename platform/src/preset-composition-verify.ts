/**
 * Verificacao das declaracoes de variaveis do projeto nativo (R4.2, Fase H — H.5).
 *
 * A composicao base e codigo confiavel e versionado; o operador nao fornece script
 * para o navegador de render. O que o operador fornece so pode aterrissar em
 * bindings declarados pela autoria: `data-composition-variables` com `id`, `type` e
 * `maxLength`, e `data-var-src` para midia. Esta camada confere exatamente isso:
 *
 *   - todo parametro da definicao existe como variavel declarada no projeto nativo,
 *     com tipo compativel (string/number/boolean/enum; `color` e vedado na v1);
 *   - o limite de texto da definicao nao excede o orcamento de exibicao declarado
 *     (`maxLength` da variavel) — acima disso a cena teria de reduzir tipografia,
 *     proibido em H.2;
 *   - todo slot de midia existe como variavel string e tem binding `data-var-src`.
 *
 * Fecha, no ambito da Fase H, o `VARIABLES_NOT_DECLARED_IN_COMPOSITION` que o
 * contrato de dados registra como nao comprovado; o gate de render continua sendo
 * `--strict-variables` (Fase O). Analise sintatica de HTML por expressao regular
 * sobre o atributo de declaracao: o JSON dentro do atributo nao pode conter
 * apostrofo, e qualquer impossibilidade de leitura sai como falha, nunca como
 * sucesso silencioso.
 */
import { readdirSync, readFileSync } from 'node:fs'
import path from 'node:path'

import { type PresetDefinition } from './preset-contract.js'

/** Codigo estavel de cada falha da verificacao do projeto nativo. */
export type PresetCompositionVerifyFailureCode =
    | 'PRESET_COMPOSITION_ROOT_INVALID'
    | 'PRESET_COMPOSITION_DECLARATION_UNPARSABLE'
    | 'PRESET_COMPOSITION_DECLARATION_DUPLICATE'
    | 'PRESET_PARAMETER_NOT_DECLARED'
    | 'PRESET_PARAMETER_TYPE_MISMATCH'
    | 'PRESET_PARAMETER_BUDGET_CONFLICT'
    | 'PRESET_SLOT_NOT_DECLARED'
    | 'PRESET_SLOT_TYPE_MISMATCH'
    | 'PRESET_SLOT_BINDING_MISSING'

export type PresetCompositionVerifyResult =
    | {
        readonly ok: true
        /** Ids declarados no projeto nativo, em ordem lexica. */
        readonly declaredVariableIds: readonly string[]
        /** Slots com binding `data-var-src` encontrado. */
        readonly boundSlotIds: readonly string[]
        readonly filesScanned: number
    }
    | {
        readonly ok: false
        readonly failureCode: PresetCompositionVerifyFailureCode
        readonly subject: string | null
        readonly message: string
    }

export interface PresetCompositionVerifyContext {
    /** Raiz do checkout; opcional quando `nativeProjectDir` substitui a resolucao. */
    readonly repoRoot?: string
    /** Substituto do diretorio do projeto nativo, apenas para testes. */
    readonly nativeProjectDir?: string
}

/** Tipos declarados pelo motor (0.9.103) que a v1 de preset aceita. */
const ENGINE_TYPES_COMPATIBLE = new Set(['string', 'number', 'boolean', 'enum'])

interface CompositionDeclaration {
    readonly id: unknown
    readonly type: unknown
    readonly maxLength?: unknown
}

function fail(failureCode: PresetCompositionVerifyFailureCode, subject: string | null, message: string): PresetCompositionVerifyResult {
    return { ok: false, failureCode, subject, message }
}

function listHtmlFiles(dir: string, collected: string[] = []): string[] {
    for (const entry of readdirSync(dir, { withFileTypes: true })) {
        const entryPath = path.join(dir, entry.name)
        if (entry.isDirectory()) {
            listHtmlFiles(entryPath, collected)
        } else if (entry.name.endsWith('.html')) {
            collected.push(entryPath)
        }
    }
    return collected
}

/**
 * Extrai o JSON do atributo de declaracao; a variavel fecha antes do `>` do elemento.
 * Um arquivo que CONTENHA o atributo mas nao produza extracao valida (JSON com
 * apostrofo corta o atributo antes do fechamento, JSON invalido) e impossibilidade
 * de leitura: sai como unparsable, nunca como arquivo sem declaracoes.
 */
function extractDeclarations(html: string): { documents: CompositionDeclaration[][] | null; unparsable: boolean } {
    const documents: CompositionDeclaration[][] = []
    const occurrences = html.split('data-composition-variables=').length - 1
    const pattern = /data-composition-variables='([\s\S]*?)'\s*>/g
    let matched = 0
    let match: RegExpExecArray | null
    while ((match = pattern.exec(html)) !== null) {
        try {
            documents.push(JSON.parse(match[1] as string) as CompositionDeclaration[])
            matched += 1
        } catch {
            return { documents: null, unparsable: true }
        }
    }
    if (occurrences !== matched) {
        return { documents: null, unparsable: true }
    }
    return { documents, unparsable: false }
}

function extractVarSrcIds(html: string): string[] {
    const ids: string[] = []
    const pattern = /data-var-src="([^"]+)"/g
    let match: RegExpExecArray | null
    while ((match = pattern.exec(html)) !== null) {
        ids.push(match[1] as string)
    }
    return ids
}

/**
 * H.5: confere que os pontos onde o operador pode atuar existem como declaracoes
 * confiaveis da autoria, com tipos e orcamentos compativeis. Falha cedo na primeira
 * incompatibilidade, sempre citando id e arquivo.
 */
export function verifyPresetComposition(definition: PresetDefinition, context: PresetCompositionVerifyContext): PresetCompositionVerifyResult {
    // `composition.project` e o proprio valor `--native-project` (caminho relativo a
    // partir da raiz do checkout, ja validado pelo contrato): nao existe segunda
    // nomenclatura a reanexar.
    const nativeProjectDir = context.nativeProjectDir ?? path.resolve(context.repoRoot ?? process.cwd(), definition.composition.project)
    let files: string[]
    try {
        files = listHtmlFiles(nativeProjectDir)
    } catch {
        return fail('PRESET_COMPOSITION_ROOT_INVALID', definition.composition.project, `Projeto nativo nao encontrado em ${nativeProjectDir}.`)
    }
    if (files.length === 0) {
        return fail('PRESET_COMPOSITION_ROOT_INVALID', definition.composition.project, `Projeto nativo sem arquivos HTML em ${nativeProjectDir}.`)
    }

    const declarations = new Map<string, { declaration: CompositionDeclaration; file: string }>()
    const varSrcIds = new Set<string>()
    for (const file of files) {
        const html = readFileSync(file, 'utf8')
        const extracted = extractDeclarations(html)
        if (extracted.unparsable) {
            return fail('PRESET_COMPOSITION_DECLARATION_UNPARSABLE', path.basename(file), `Declaracao de variaveis nao pode ser interpretada em ${path.basename(file)}.`)
        }
        for (const document of extracted.documents ?? []) {
            for (const declaration of document) {
                const id = declaration.id
                if (typeof id !== 'string') {
                    return fail('PRESET_COMPOSITION_DECLARATION_UNPARSABLE', path.basename(file), `Declaracao sem id textual em ${path.basename(file)}.`)
                }
                const existing = declarations.get(id)
                if (existing !== undefined) {
                    return fail('PRESET_COMPOSITION_DECLARATION_DUPLICATE', id, `Variavel "${id}" declarada duas vezes: ${existing.file} e ${path.basename(file)}.`)
                }
                declarations.set(id, { declaration, file: path.basename(file) })
            }
        }
        for (const id of extractVarSrcIds(html)) {
            varSrcIds.add(id)
        }
    }

    for (const parameter of definition.parameters) {
        const found = declarations.get(parameter.id)
        if (found === undefined) {
            return fail('PRESET_PARAMETER_NOT_DECLARED', parameter.id, `Parametro "${parameter.id}" nao esta declarado em data-composition-variables do projeto nativo.`)
        }
        if (typeof found.declaration.type !== 'string' || !ENGINE_TYPES_COMPATIBLE.has(found.declaration.type)) {
            return fail('PRESET_PARAMETER_TYPE_MISMATCH', parameter.id, `Tipo "${String(found.declaration.type)}" da declaracao de "${parameter.id}" nao e compativel com a v1.`)
        }
        if (found.declaration.type !== parameter.type) {
            return fail('PRESET_PARAMETER_TYPE_MISMATCH', parameter.id, `Parametro "${parameter.id}" e ${parameter.type} no contrato e ${found.declaration.type} no projeto nativo.`)
        }
        if (
            typeof parameter.maxLength === 'number' &&
            typeof found.declaration.maxLength === 'number' &&
            parameter.maxLength > found.declaration.maxLength
        ) {
            return fail(
                'PRESET_PARAMETER_BUDGET_CONFLICT',
                parameter.id,
                `Parametro "${parameter.id}" permite ${parameter.maxLength} caracteres; a cena declara orcamento de ${found.declaration.maxLength}. Reduza o limite do contrato.`,
            )
        }
    }

    for (const slot of definition.mediaSlots) {
        const found = declarations.get(slot.id)
        if (found === undefined) {
            return fail('PRESET_SLOT_NOT_DECLARED', slot.id, `Slot de midia "${slot.id}" nao esta declarado em data-composition-variables do projeto nativo.`)
        }
        if (found.declaration.type !== 'string') {
            return fail('PRESET_SLOT_TYPE_MISMATCH', slot.id, `Slot de midia "${slot.id}" precisa ser variavel string; declarado como ${String(found.declaration.type)}.`)
        }
        if (!varSrcIds.has(slot.id)) {
            return fail('PRESET_SLOT_BINDING_MISSING', slot.id, `Slot de midia "${slot.id}" sem binding data-var-src no projeto nativo.`)
        }
    }

    return {
        ok: true,
        declaredVariableIds: [...declarations.keys()].sort(),
        boundSlotIds: [...varSrcIds].sort(),
        filesScanned: files.length,
    }
}
