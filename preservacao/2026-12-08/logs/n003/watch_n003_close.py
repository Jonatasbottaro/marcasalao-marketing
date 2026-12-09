import json
import sys
import time
import urllib.error
import urllib.request

OWNER = "Jonatasbottaro"
REPO = "marcasalao-marketing"
HEAD_SHA = "66ce21b00bb8890bd8afa76328f9e6e3561174c6"
HEAD_REF = "codex/n003-operational-readiness"
BASE_URL = f"https://api.github.com/repos/{OWNER}/{REPO}"
POLL_SECONDS = 180
CHECK_EVERY = 3
DEADLINE_SECONDS = 2400


def get(url):
    req = urllib.request.Request(
        url,
        headers={
            "User-Agent": "n003-closure-watch",
            "Accept": "application/vnd.github+json",
            "X-GitHub-Api-Version": "2022-11-28",
        },
    )
    with urllib.request.urlopen(req, timeout=25) as res:
        return json.load(res), res.headers


def now():
    return time.strftime("%H:%M:%SZ", time.gmtime())


print(f"WATCH_STARTED {now()} head={HEAD_SHA[:7]} deadline={DEADLINE_SECONDS // 60}min", flush=True)

start = time.time()
tick = 0
rate_limited = False
last_states = None

while time.time() - start < DEADLINE_SECONDS:
    tick += 1
    try:
        prs, hdr = get(f"{BASE_URL}/pulls?state=all&sort=created&direction=desc&per_page=5")
        remaining = hdr.get("X-RateLimit-Remaining")
        rate_limited = False
        match = [p for p in prs if (p.get("head") or {}).get("ref") == HEAD_REF]
        if match:
            p = match[0]
            print(
                "PR_FOUND "
                f"#{p['number']} {p['html_url']} draft={p['draft']} state={p['state']} "
                f"base={p['base']['ref']}@{p['base']['sha'][:7]} head={p['head']['sha'][:7]} "
                f"commits={p.get('commits')} files={p.get('changed_files')} "
                f"+{p.get('additions')}/-{p.get('deletions')} mergeable_state={p.get('mergeable_state')} "
                f"created={p['created_at']}",
                flush=True,
            )
            sys.exit(0)
        if tick % 6 == 1:
            print(
                f"WAIT {now()} newest_pr=#{prs[0]['number'] if prs else 'none'} "
                f"no head {HEAD_REF} | ratelimit_remaining={remaining}",
                flush=True,
            )

        if tick % CHECK_EVERY == 1:
            cr, _ = get(f"{BASE_URL}/commits/{HEAD_SHA}/check-runs")
            states = tuple(
                sorted(
                    (
                        c["name"].split(" ")[0],
                        c["name"].split(" ")[-1],
                        c["status"],
                        str(c["conclusion"]),
                    )
                    for c in cr.get("check_runs", [])
                )
            )
            if states != last_states:
                print(f"CHECKS {now()} total={cr.get('total_count')}", flush=True)
                for s in states:
                    print("  " + " ".join(s), flush=True)
                last_states = states
    except urllib.error.HTTPError as exc:
        if exc.code in (403, 429):
            if not rate_limited:
                print(f"RATE_LIMITED {now()} http={exc.code} waiting out quota, no verdict implied", flush=True)
            rate_limited = True
        else:
            print(f"POLL_HTTP_ERROR {now()} code={exc.code} {exc.reason} (not a negative result)", flush=True)
    except Exception as exc:
        print(f"POLL_ERROR {now()} {type(exc).__name__}: {exc} (not a negative result)", flush=True)

    time.sleep(POLL_SECONDS)

print(f"WAIT_DEADLINE {now()} PR {HEAD_REF} ainda não existe; nenhum check pull_request lido", flush=True)
