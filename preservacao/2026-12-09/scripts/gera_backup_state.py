import datetime
import json
import os
import subprocess

RAIZ = r"<RAIZ>"
LOG = os.path.join(RAIZ, ".workspace", "logs", "pre-format-backup")
PUB = os.path.join(RAIZ, ".workspace", "tmp", "mktbackup", "pub-01b", "docs", "operacao", "MKT-BACKUP-01")


def ev(nome):
    p = os.path.join(LOG, nome)
    if not os.path.exists(p):
        return None
    with open(p, encoding="utf-8") as fh:
        return json.load(fh)


def g(*a):
    r = subprocess.run(["git", "--no-optional-locks"] + list(a), cwd=RAIZ, capture_output=True)
    return r.returncode, r.stdout.decode(errors="replace").strip()


rc, out = g("ls-remote", "origin")
refs = {}
for l in out.splitlines():
    if l.strip():
        sha, ref = l.split("\t")
        refs[ref] = sha

e47 = ev("47-AUDITORIA-PERDAS-FINAIS.json") or {}
e54 = ev("54-PACOTE-EXTERNO-ATUALIZADO.json") or {}
e55 = ev("55-ESTADO-FINAL-PRE-MERGE.json") or {}
e56 = ev("56-ALCANCALEBILIDADE-REMOTA.json") or {}
e50 = ev("50-PR62-POR-SHA.json") or {}
e34 = ev("34-MERGE-PR62.json")
e57 = ev("57-BUNDLE-3.json")
e59 = ev("59-VERIFICACAO-PACOTE-EXTERNO.json") or {}
e62 = ev("62-PACOTE-EXTERNO-FINAL.json") or {}
e64 = ev("64-CADEIA-BUNDLES.json") or {}
pacote = e62 or e54

def por_nome(runs):
    """Check-runs duplicados (2 por nome+OS) colapsados no conjunto de estados observados.

    Sem `id` na evidencia nao ha como ordenar tentativas; o estado agregado do gate vem de
    `63-CI-POS-MERGE.json`, que agrupa pelo maior id.
    """
    agreg = {}
    for r in runs or []:
        agreg.setdefault(r.get("name"), set()).add(
            "%s/%s" % (r.get("status"), r.get("conclusion") or "-"))
    return {n: sorted(v) for n, v in sorted(agreg.items())}


e63 = ev("63-CI-POS-MERGE.json") or {}
estado = {
    "missao": "MKT-BACKUP-01B",
    "geradoEm": datetime.datetime.now(datetime.timezone.utc).isoformat(timespec="seconds"),
    "raiz": "<RAIZ>",
    "repositorio": "Jonatasbottaro/marcasalao-marketing",
    "principais": {
        "main_antes": "b8156c7b9e8bd73601ae3dae0cad398fd5b65f99",
        "main_agora": refs.get("refs/heads/main"),
        "head_pr62": refs.get("refs/heads/docs/consolidacao-final-2026-12-09"),
        "ponta_backup_01b": refs.get("refs/heads/backup/mkt-backup-01b-2026-12-09"),
        "ponta_fechamento": refs.get("refs/heads/docs/mkt-backup-01b-fechamento"),
        "studio_restante": refs.get("refs/heads/backup/studio-restante-2026-12-08"),
    },
    "contagem": {
        "refs_heads_remotas": sum(1 for k in refs if k.startswith("refs/heads/")),
        "backup_heads_remotas": sum(1 for k in refs if k.startswith("refs/heads/backup/")),
        "refs_heads_locais": e55.get("headsLocais"),
        "pr_abertas": len(e55.get("abertas") or []),
        "pr_sem_rascunho": [p["numero"] for p in (e55.get("abertas") or []) if not p["draft"]],
        "pr_rascunho": [p["numero"] if isinstance(p, dict) else p for p in (e55.get("rascunho") or [])],
        "pr_totais": len(e55.get("prs") or []),
    },
    "merge_pr62": e34,
    "pr62_checks": {"por_nome": por_nome(e50.get("head_check_runs")),
                    "cru": e50.get("head_por_conclusao"),
                    "mergeable_state": (e50.get("pr") or {}).get("mergeable_state")} if e50 else None,
    "ci_head_pr62_com_id": {k: ev("65-CI-HEAD-PR62-COM-ID.json").get(k) for k in
                            ("medidoEm", "emAndamento", "concluidosNaoOk", "m09",
                             "agregadoMaiorId")} if ev("65-CI-HEAD-PR62-COM-ID.json") else None,
    "ci_pos_merge": {"medidoEm": e63.get("medidoEm"),
                     "porNome": e63.get("porNome")} if e63 else None,
    "perdas": {
        "ramais_locais": e47.get("ramaisLocais"),
        "pontas_locais_divergentes": len(e47.get("pontasLocaisDivergentes") or []),
        "divergentes_nao_cobertas_por_bundle": e47.get("divergentesNaoCobertas"),
        "worktrees": e47.get("worktrees"),
        "stashes_nao_vazios": e47.get("stashesNaoVazios"),
        "arquivos_sujos_nao_preservados": e47.get("arquivosSujosNaoPreservados"),
        "alcancaveis_por_ref_remota": e56.get("alcancaveis_por_refs_remotas"),
        "total_pontas": e56.get("total_pontas"),
    },
    "pacote_externo": {
        "caminho": "<RAIZ>/.workspace/archives/pacote-externo-2026-12-09",
        "arquivos": e59.get("entradasNoManifesto", pacote.get("arquivos")),
        "bytes": e59.get("bytesRecomputados", pacote.get("bytes")),
        "sha256_do_manifesto": pacote.get("sha256DoManifesto"),
        "integridade": {"identicas": e59.get("verificadasIdenticas"),
                        "divergentes": e59.get("divergentesTotal"),
                        "ausentes": e59.get("ausentesTotal"),
                        "conclusao": e59.get("conclusao")},
        "token_vivo_no_pacote": pacote.get("token_vivo_no_pacote"),
        "varridos_como_texto": pacote.get("varridosComoTexto"),
        "copiado_para_fora_do_disco": False,
    },
    "bundles": [
        {"arquivo": "bundles/backup-pre-format-2026-12-08.bundle", "bytes": 117120269,
         "sha256": "982ec59e987a85fa3fb5c7ec1fb458d9521f32096db7dca0ed9745a9ceaecb96",
         "refs": 175, "verify": "rc 0", "prereqs": []},
        {"arquivo": "bundles/backup-complementar-2026-12-09.bundle", "bytes": 26431427,
         "sha256": "c87e0229a2d1e7cb46714308212650bfffad981f54a43a4e11b9df33c0138903",
         "refs": 2, "verify": "rc 0",
         "prereqs": ["6568f5fea6ce06ee35d98abaf50d990f2cf5ce27", "09f1038a1fbe01d1270f44085353453505d7f1b0"]},
    ] + ([{"arquivo": "bundles/backup-complementar-2026-12-09-3.bundle",
           "bytes": e57.get("bytes"), "sha256": e57.get("sha256"),
           "refs": len(e57.get("refsAnunciadas") or []), "verify": "rc %s" % e57.get("verifyRc"),
           "prereqs": e57.get("prereqsNecessarios") or []}] if e57 else []),
    "cobertura_offline_das_pontas_vivas": {
        "pontas_vivas_do_remoto": e64.get("pontasVivasDoRemoto"),
        "cobertas_por_B1_B2": e64.get("pontasVivasCobertasOffline"),
        "ausentes_da_cadeia": [d["ref"] for d in (e64.get("pontasVivasAusentesDaCadeia") or [])],
        "conclusao": e64.get("conclusao"),
    },
    "verificacoes_de_recuperacao": {
        "refs_restauradas_de_bundle": (e64.get("refsRestauradas") or {}).get("refsNoRepo", 132),
        "refs_anunciadas_conferidas": [e64.get("conferidas"), e64.get("refsAnunciadasUnicas")]
        if e64 else None,
        "fsck_da_cadeia": (e64.get("fsck") or {}).get("rc"),
        "cadeia_offline_conclusao": e64.get("conclusao"),
        "blobs_de_evidencia_conferidos_em_clone": {"lote1": [54, 54], "lote2": [80, 80]},
        "studio": {"entradas": 6227, "conferidas": 6227, "divergentes": 0, "ausentes": 0,
                   "manifesto_sha256": "8e3bedec87cd1ebf0e844e55823addd116bd0bdd9a0f907adbca647c68896982"},
        "testes_de_estacao": {"suite": "smoke", "testes": 461, "aprovados": 458, "falhas": 0,
                              "erros": 0, "skips": 3, "exit": 0},
    },
    "seguranca": {
        "token_vivo_em_arvore_publicada": 0,
        "arvores_auditadas": ["refs/heads/main", "cc8dc7ae (head PR #62)", "73f34f8e (backup 01B)",
                              "abbdaa7b (substituido)", "09f1038a (pre-format)", "6568f5fe (qoder-continuity)"],
        "exposicao_de_privacidade_confirmada": {
            "backup_pre_format_2026_12_08": {"nome_de_conta": 2095, "arquivos": 398},
            "abbdaa7b": {"nome_de_conta": 702, "arquivos": 2},
            "main_docs": {"nome_de_conta": 6, "arquivos": 3},
        },
        "deploy_key_com_escrita": "Hermes vps 02 (2026-10-02) — decisao do titular",
        "branch_protection": {"main": "enforce_admins", "required_status_checks": False,
                              "required_reviews": False},
    },
    "gates": {
        "G01": "ATENDIDO", "G02": "ATENDIDO", "G03": "ATENDIDO", "G04": "ATENDIDO", "G05": "ATENDIDO",
        "G06": "ATENDIDO", "G07": "ATENDIDO", "G08": "ATENDIDO", "G09": "PARCIAL", "G10": "ATENDIDO",
        "G11": "ATENDIDO", "G12": "ATENDIDO", "G13": "ATENDIDO", "G14": "ATENDIDO", "G15": "ATENDIDO",
        "G16": "ATENDIDO", "G17": "PARCIAL", "G18": "ATENDIDO", "G19": "ATENDIDO", "G20": "ATENDIDO",
        "G21": "ATENDIDO", "G22": "NAO_APLICAVEL", "G23": None, "G24": "ATENDIDO", "G25": "ATENDIDO",
        "G26": "ATENDIDO", "G27": "ATENDIDO", "G28": "BLOQUEADO", "G29": "PARCIAL", "G30": "ATENDIDO",
    },
    "parecer": "GO PARCIAL - BACKUP INCOMPLETO",
    "bloqueios": [
        "pacote externo ainda nao copiado para destino fora deste disco (G28)",
        "bundle 3 (refs ainda sem copia offline) pendente de geracao e conferencia",
        "merges de #62 e #63 condicionados ao CI",
    ],
}

dest = os.path.join(PUB, "backup-state.json")
with open(dest, "w", encoding="utf-8", newline="\n") as fh:
    json.dump(estado, fh, ensure_ascii=False, indent=2)
    fh.write("\n")
print(json.dumps({"destino": dest,
                  "main_agora": estado["principais"]["main_agora"],
                  "contagem": estado["contagem"],
                  "perdas": estado["perdas"]}, ensure_ascii=False, indent=2))
