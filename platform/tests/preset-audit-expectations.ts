/**
 * Expectativas independentes da auditoria AUD-01.2 / MS-CI-1003.
 *
 * Estes valores foram revisados a partir dos arquivos versionados, do registro de templates,
 * da allowlist do tenant e do historico Git. Nao sao derivados em runtime de nenhuma lista de
 * producao: se uma preset, um hash ou um metadado mudar sem decisao registrada, o teste falha.
 *
 * Estado de integridade:
 *   - `verified`: arquivo real, registro e allowlist coincidem na estacao atual.
 *   - `blocked-stale-registry`: o registro ainda aponta o hash anterior a limpeza de whitespace
 *     (commit ae44bc21) e a allowlist nao contem o hash atual; trocar o hash exige decisao do
 *     titular. O estado fica registrado como BLOCKED, sem relaxar a conferencia.
 */

export type PresetIntegrityAuditState = 'verified' | 'blocked-stale-registry'

export interface ApprovedPresetExpectation {
    readonly presetId: string
    readonly version: string
    readonly definitionPath: string
    readonly project: string
    readonly status: 'experimental'
    readonly category: 'demonstracao-produto-saas'
    readonly sceneCount: number
    readonly totalDurationMs: number
    readonly parameterCount: number
    readonly mediaSlotCount: number
    readonly profileIds: readonly string[]
    readonly contentSha256: string
    readonly rawSha256: string
    readonly files: number
    readonly registeredIn: string
    readonly evidence: string
    readonly integrityState: PresetIntegrityAuditState
    /** Hash real da arvore atual quando o registro diverge (caso BLOCKED). */
    readonly observedContentSha256?: string
}

/**
 * Inventario instalado aprovado para auditoria: as tres definicoes versionadas em `presets/`
 * e as tres entradas do registro de templates. Ordem = ordenacao do catalogo (id, semver).
 */
export const APPROVED_INSTALLED_PRESETS: readonly ApprovedPresetExpectation[] = [
    {
        presetId: 'pc-saas-product-showcase',
        version: '1.0.0',
        definitionPath: 'presets/pc-saas-product-showcase/1.0.0.json',
        project: 'renderers/hyperframes/compositions/marca-salao/pc-saas-product-showcase',
        status: 'experimental',
        category: 'demonstracao-produto-saas',
        sceneCount: 5,
        totalDurationMs: 25000,
        parameterCount: 23,
        mediaSlotCount: 5,
        profileIds: ['facebook-reels-video', 'instagram-reels-video', 'youtube-shorts'],
        contentSha256: '8bf0e9dcca176b21a37afea850c56e3c69d0c6bfc693f0595544dcab470c1080',
        rawSha256: '8bf0e9dcca176b21a37afea850c56e3c69d0c6bfc693f0595544dcab470c1080',
        files: 20,
        registeredIn: 'a29bbf4b1f673e8a3820909a95374c54344f51f2',
        evidence: 'docs/planejamento/R42-FASE-I.md',
        integrityState: 'verified',
    },
    {
        presetId: 'pc-saas-product-showcase-v2',
        version: '1.0.0',
        definitionPath: 'presets/pc-saas-product-showcase-v2/1.0.0.json',
        project: 'renderers/hyperframes/compositions/marca-salao/pc-saas-product-showcase-v2',
        status: 'experimental',
        category: 'demonstracao-produto-saas',
        sceneCount: 7,
        totalDurationMs: 23000,
        parameterCount: 14,
        mediaSlotCount: 5,
        profileIds: ['facebook-reels-video', 'instagram-reels-video'],
        contentSha256: '3620f77806f9d88e54f2df51ffbe89acc98cf0bdf5ee1ffc8265cb116f1d3d72',
        rawSha256: '3620f77806f9d88e54f2df51ffbe89acc98cf0bdf5ee1ffc8265cb116f1d3d72',
        files: 24,
        registeredIn: 'dadd54cc68bbe31b279943f46a3a7336ea1e4c67',
        evidence: 'HF-FIRST-06F.3 preset MS SaaS Showcase V2',
        integrityState: 'verified',
    },
    {
        presetId: 'pc-saas-product-showcase-v2-compact',
        version: '1.0.0',
        definitionPath: 'presets/pc-saas-product-showcase-v2-compact/1.0.0.json',
        project: 'renderers/hyperframes/compositions/marca-salao/pc-saas-product-showcase-v2-compact',
        status: 'experimental',
        category: 'demonstracao-produto-saas',
        sceneCount: 4,
        totalDurationMs: 13000,
        parameterCount: 10,
        mediaSlotCount: 2,
        profileIds: ['facebook-reels-video', 'instagram-reels-video'],
        contentSha256: '37b3921c9d603fcb4afc1cc1fdc82371355b6f6abfbf3f32c7b64e15a49d6637',
        rawSha256: '37b3921c9d603fcb4afc1cc1fdc82371355b6f6abfbf3f32c7b64e15a49d6637',
        files: 18,
        registeredIn: 'dadd54cc68bbe31b279943f46a3a7336ea1e4c67',
        evidence: 'HF-FIRST-06F.4C preset MS SaaS Showcase V2 Compact',
        integrityState: 'blocked-stale-registry',
        observedContentSha256: 'd4bf9ad9076eaab8a178c7a1c968a41f5876fb937c7b5a7e4b30b51c73d6f8cd',
    },
]

/**
 * Snapshot revisado da allowlist vigente em `tenants/marca-salao/guardrails.json`.
 * O teste de igualdade exata recusa qualquer hash nao autorizado, removido ou reordenado.
 * `blocked-*` registra pendencias de decisao do titular; nao significa autorizacao comercial.
 */
export const TENANT_ALLOWLIST_AUDIT = [
    {
        hash: 'cc36aeabec03529aac63dc7f51c62d7a438eed58287f2f60e7ac31d7768fc9c3',
        origin: 'reel-v4 (projecao de conteudo)',
        verdict: 'historical-compat',
    },
    {
        hash: 'cd733af07f33d3ca25749b2cc5ee5a10e691aba99072003147521c0f4d650888',
        origin: 'reel-v4 (blob LF commitado)',
        verdict: 'historical-compat',
    },
    {
        hash: '05f2d153a862a6a38c4ff425997b8d9d554c2df481e6bd4e332a3dea813f25e1',
        origin: 'ns001-hf-v1',
        verdict: 'historical-compat',
    },
    {
        hash: '58e3930171ed67c1565552fa29352fc61ccfe65ab816754f216e7015ae57afd7',
        origin: 'ns001-hf-v11',
        verdict: 'historical-compat',
    },
    {
        hash: '8bf0e9dcca176b21a37afea850c56e3c69d0c6bfc693f0595544dcab470c1080',
        origin: 'pc-saas-product-showcase',
        verdict: 'approved-current',
    },
    {
        hash: 'c7c020a063b2f24200b814ba3b5909f0930bbc0f98e0e827cef6b07bd606b60a',
        origin: 'pc-saas-product-showcase-v2 pre-e245a08d (sem arquivo atual)',
        verdict: 'blocked-orphan-retain',
    },
    {
        hash: '3620f77806f9d88e54f2df51ffbe89acc98cf0bdf5ee1ffc8265cb116f1d3d72',
        origin: 'pc-saas-product-showcase-v2',
        verdict: 'approved-current',
    },
    {
        hash: '37b3921c9d603fcb4afc1cc1fdc82371355b6f6abfbf3f32c7b64e15a49d6637',
        origin: 'pc-saas-product-showcase-v2-compact pre-ae44bc21 (defasado)',
        verdict: 'blocked-stale-registry',
    },
] as const

export const TENANT_ALLOWLIST_SHA256: readonly string[] = TENANT_ALLOWLIST_AUDIT.map((entry) => entry.hash)
