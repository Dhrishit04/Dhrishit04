"""Render animated stats, top-languages and repo-pin cards from the GitHub GraphQL API.

Usage:  GITHUB_TOKEN=... python scripts/profile_cards.py <login> <out_dir>
        python scripts/profile_cards.py --demo <out_dir>        (fake data, no network)

Writes <out_dir>/stats.svg, top-langs.svg, recent.svg and pin-<repo>.svg (each with a -light twin).
Replaces the shared github-readme-stats instance, which rate-limits and serves
broken images. Only public, non-fork repositories are counted.
"""
import json
import os
import sys
import textwrap
import urllib.request
from html import escape

from theme import write_themed

PINS = ["Tournament-Tracker", "Tesseract", "Tournament_Tracker_Pro", "HealthSim", "MyFER", "My_Medisage"]
# Notebook outputs inflate byte counts, so they would swamp the language card.
EXCLUDED_LANGS = {"Jupyter Notebook"}
TOP_LANGS = 6

BG, BORDER, TEXT, MUTED, ACCENT, ACCENT2 = "#0D1117", "#30363D", "#C9D1D9", "#8B949E", "#00D9FF", "#A371F7"
FONT = '"Segoe UI",Ubuntu,"Helvetica Neue",Sans-Serif'

QUERY = """query($login: String!) {
  user(login: $login) {
    name
    followers { totalCount }
    pullRequests { totalCount }
    issues { totalCount }
    repositoriesContributedTo(contributionTypes: [COMMIT, PULL_REQUEST, ISSUE, REPOSITORY]) { totalCount }
    contributionsCollection {
      totalCommitContributions
      contributionCalendar { totalContributions }
    }
    repositories(first: 100, ownerAffiliations: OWNER, privacy: PUBLIC, isFork: false) {
      nodes {
        name description stargazerCount forkCount
        primaryLanguage { name color }
        languages(first: 10, orderBy: {field: SIZE, direction: DESC}) { edges { size node { name color } } }
      }
    }
  }
}"""


RECENT_QUERY = """query($login: String!) {
  user(login: $login) {
    repositories(first: 4, ownerAffiliations: OWNER, privacy: PUBLIC, isFork: false,
                 orderBy: {field: PUSHED_AT, direction: DESC}) {
      nodes {
        name pushedAt
        primaryLanguage { name color }
        defaultBranchRef { target { ... on Commit { messageHeadline } } }
      }
    }
  }
}"""


def fetch(login, token, query=QUERY):
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=json.dumps({"query": query, "variables": {"login": login}}).encode(),
        headers={"Authorization": f"bearer {token}", "Content-Type": "application/json"},
    )
    with urllib.request.urlopen(req, timeout=30) as r:
        body = json.load(r)
    if "errors" in body:
        raise SystemExit(f"GraphQL error: {body['errors']}")
    return body["data"]["user"]


def demo_data():
    lang = lambda n, c, s: {"size": s, "node": {"name": n, "color": c}}
    repo = lambda n, d, l, c, s: {"name": n, "description": d, "stargazerCount": s, "forkCount": 0,
                                  "primaryLanguage": {"name": l, "color": c},
                                  "languages": {"edges": [lang(l, c, 50000)]}}
    repos = [repo(n, f"{n} demo description that is long enough to need wrapping onto a second line of the card.",
                  "TypeScript", "#3178C6", i % 3) for i, n in enumerate(PINS)]
    repos[0]["languages"]["edges"] += [lang("Python", "#3572A5", 30000), lang("Java", "#B07219", 12000),
                                       lang("CSS", "#663399", 5000), lang("Rust", "#DEA584", 4000)]
    return {"name": "Demo User", "followers": {"totalCount": 4}, "pullRequests": {"totalCount": 2},
            "issues": {"totalCount": 0}, "repositoriesContributedTo": {"totalCount": 1},
            "contributionsCollection": {"totalCommitContributions": 312,
                                        "contributionCalendar": {"totalContributions": 472}},
            "repositories": {"nodes": repos}}


def demo_recent():
    mk = lambda n, d, m: {"name": n, "pushedAt": d, "primaryLanguage": {"name": "TypeScript", "color": "#3178C6"},
                          "defaultBranchRef": {"target": {"messageHeadline": m}}}
    return [mk("Tournament-Tracker", "2026-12-02T18:20:00Z", "Add season archive export"),
            mk("Tesseract", "2026-11-28T09:02:00Z", "Stream partial transcripts over IPC"),
            mk("Dhrishit04", "2026-11-25T22:41:00Z", "Self-host stats cards"),
            mk("HealthSim", "2026-11-10T12:00:00Z", "Tune risk thresholds")]


def ago(iso, now):
    from datetime import datetime
    d = (now - datetime.fromisoformat(iso.replace("Z", "+00:00"))).total_seconds()
    for unit, sec in (("d", 86400), ("h", 3600), ("m", 60)):
        if d >= sec:
            return f"{int(d // sec)}{unit} ago"
    return "just now"


def recent_card(repos, now):
    w, h = 830, 60 + 34 * len(repos)
    css = ".live{animation:live 1.4s ease-in-out infinite}@keyframes live{50%{r:9;fill-opacity:.2}}"
    out = svg_open(w, h, "Recently active public repositories", css)
    out += ['<text class="t" x="25" y="35">Recently Shipped</text>',
            f'<circle class="live" cx="190" cy="29" r="5" fill="#7EE787"/><circle cx="190" cy="29" r="4" fill="#7EE787"/>',
            f'<text x="203" y="34" style="font-size:12px;fill:{MUTED}">auto-refreshed every 12h from public repos</text>']
    for i, r in enumerate(repos):
        y = 70 + i * 34
        lang = r["primaryLanguage"] or {"color": MUTED}
        msg = ((r.get("defaultBranchRef") or {}).get("target") or {}).get("messageHeadline") or ""
        msg = msg if len(msg) <= 62 else msg[:61] + "…"
        out.append(f'<g class="in" style="animation-delay:{.2 + i * .18:.2f}s">'
                   f'<circle cx="31" cy="{y - 4}" r="5" fill="{lang["color"] or MUTED}"/>'
                   f'<text x="45" y="{y}" style="font-size:13.5px;font-weight:600;fill:{ACCENT}">{escape(r["name"])}</text>'
                   f'<text x="235" y="{y}" style="font-size:13px;fill:{TEXT}">{escape(msg)}</text>'
                   f'<text x="{w - 25}" y="{y}" text-anchor="end" style="font-size:12px;fill:{MUTED}">{ago(r["pushedAt"], now)}</text></g>')
    out.append("</svg>")
    return "\n".join(out)


def svg_open(w, h, label, extra_css=""):
    return [f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{escape(label)}">',
            "<style>",
            f"text{{font-family:{FONT};fill:{TEXT}}}",
            ".t{font-size:18px;font-weight:600;fill:" + ACCENT + "}",
            ".in{opacity:0;animation:in .6s ease-out forwards}",
            "@keyframes in{from{opacity:0;transform:translateX(-8px)}to{opacity:1;transform:none}}",
            ".bd{stroke-dasharray:60 1400;animation:sweep 6s linear infinite}",
            "@keyframes sweep{to{stroke-dashoffset:-1460}}",
            extra_css, "</style>",
            f'<rect x=".5" y=".5" width="{w - 1}" height="{h - 1}" rx="10" fill="{BG}" stroke="{BORDER}"/>',
            # a short bright dash that keeps travelling around the border
            f'<rect class="bd" x=".5" y=".5" width="{w - 1}" height="{h - 1}" rx="10" fill="none" stroke="{ACCENT}" stroke-width="1.5" pathLength="1460"/>']


def stats_card(u):
    rows = [("★", "Total Stars", sum(r["stargazerCount"] for r in u["repositories"]["nodes"])),
            ("⎇", "Commits (last 12 months)", u["contributionsCollection"]["totalCommitContributions"]),
            ("⇄", "Pull Requests", u["pullRequests"]["totalCount"]),
            ("!", "Issues", u["issues"]["totalCount"]),
            ("⌂", "Public Repositories", len(u["repositories"]["nodes"])),
            ("♟", "Contributed to", u["repositoriesContributedTo"]["totalCount"])]
    total = u["contributionsCollection"]["contributionCalendar"]["totalContributions"]
    w, h, circ = 480, 215, 2 * 3.14159 * 42
    # one animation list: a second class with its own `animation` would override the draw-in
    css = (f".ring{{stroke-dasharray:{circ:.1f};stroke-dashoffset:{circ:.1f};"
           "animation:ring 1.8s ease-out .4s forwards,glow 3s ease-in-out 2.2s infinite}"
           "@keyframes ring{to{stroke-dashoffset:0}}@keyframes glow{50%{stroke-opacity:.35}}")
    out = svg_open(w, h, f"{u['name']}'s GitHub stats", css)
    out.append(f'<text class="t" x="25" y="35">{escape(u["name"] or "")}\'s GitHub Stats</text>')
    for i, (icon, label, val) in enumerate(rows):
        y = 68 + i * 24
        out.append(f'<g class="in" style="animation-delay:{.15 + i * .15:.2f}s">'
                   f'<text x="25" y="{y}" style="fill:{ACCENT};font-size:14px">{icon}</text>'
                   f'<text x="48" y="{y}" style="font-size:14px;font-weight:600">{label}:</text>'
                   f'<text x="275" y="{y}" style="font-size:14px;font-weight:700">{val}</text></g>')
    cx, cy = 390, 118
    out += [f'<circle cx="{cx}" cy="{cy}" r="42" fill="none" stroke="{ACCENT}" stroke-opacity=".15" stroke-width="7"/>',
            f'<circle class="ring" cx="{cx}" cy="{cy}" r="42" fill="none" stroke="{ACCENT}" stroke-width="7" '
            f'stroke-linecap="round" transform="rotate(-90 {cx} {cy})"/>',
            f'<text class="in" x="{cx}" y="{cy + 7}" text-anchor="middle" style="font-size:22px;font-weight:700;animation-delay:1.2s">{total}</text>',
            f'<text class="in" x="{cx}" y="{cy + 64}" text-anchor="middle" style="font-size:11px;fill:{MUTED};animation-delay:1.4s">contributions this year</text>',
            "</svg>"]
    return "\n".join(out)


def langs_card(u):
    totals = {}
    for r in u["repositories"]["nodes"]:
        for e in r["languages"]["edges"]:
            n = e["node"]["name"]
            if n in EXCLUDED_LANGS:
                continue
            totals.setdefault(n, [0, e["node"]["color"] or MUTED])[0] += e["size"]
    top = sorted(totals.items(), key=lambda kv: -kv[1][0])[:TOP_LANGS]
    s = sum(v[0] for _, v in top) or 1
    w, h = 350, 215
    css = (".bar{transform-box:fill-box;transform-origin:left;transform:scaleX(0);animation:grow 1s ease-out forwards}"
           "@keyframes grow{to{transform:scaleX(1)}}")
    out = svg_open(w, h, "Most used languages", css)
    out.append('<text class="t" x="25" y="35">Most Used Languages</text>')
    # stacked bar across the top, one segment per language
    x, bw = 25, w - 50
    out.append(f'<clipPath id="c"><rect x="25" y="50" width="{bw}" height="8" rx="4"/></clipPath><g clip-path="url(#c)">')
    for i, (n, (sz, col)) in enumerate(top):
        seg = bw * sz / s
        out.append(f'<rect class="bar" x="{x:.1f}" y="50" width="{seg + .5:.1f}" height="8" fill="{col}" style="animation-delay:{i * .18:.2f}s"/>')
        x += seg
    out.append("</g>")
    for i, (n, (sz, col)) in enumerate(top):
        y = 85 + i * 22
        pct = 100 * sz / s
        out.append(f'<g class="in" style="animation-delay:{.3 + i * .12:.2f}s">'
                   f'<circle cx="31" cy="{y - 4}" r="5" fill="{col}"/>'
                   f'<text x="44" y="{y}" style="font-size:12px">{escape(n)}</text>'
                   f'<rect x="150" y="{y - 9}" width="130" height="6" rx="3" fill="{BORDER}"/>'
                   f'<rect class="bar" x="150" y="{y - 9}" width="{max(130 * pct / 100, 3):.1f}" height="6" rx="3" fill="{col}" '
                   f'style="animation-delay:{.5 + i * .12:.2f}s"/>'
                   f'<text x="{w - 25}" y="{y}" text-anchor="end" style="font-size:12px;fill:{MUTED}">{pct:.1f}%</text></g>')
    out.append("</svg>")
    return "\n".join(out)


def pin_card(r):
    w, h = 400, 125
    desc = textwrap.wrap(r["description"] or "No description provided.", 58)
    if len(desc) > 2:
        desc = desc[:2]
        desc[1] = desc[1][:55].rstrip() + "…"
    lang = r["primaryLanguage"] or {"name": "—", "color": MUTED}
    out = svg_open(w, h, f"{r['name']} repository card")
    out.append(f'<g class="in"><text x="25" y="35" style="fill:{ACCENT};font-size:16px;font-weight:600">'
               f'▣  {escape(r["name"])}</text></g>')
    for i, line in enumerate(desc):
        out.append(f'<text class="in" x="25" y="{60 + i * 17}" style="font-size:12.5px;fill:{MUTED};animation-delay:{.2 + i * .1:.2f}s">{escape(line)}</text>')
    out.append(f'<g class="in" style="animation-delay:.45s">'
               f'<circle cx="31" cy="101" r="6" fill="{lang["color"] or MUTED}"/>'
               f'<text x="44" y="105" style="font-size:12.5px">{escape(lang["name"])}</text>'
               f'<text x="170" y="105" style="font-size:12.5px">★ {r["stargazerCount"]}</text>'
               f'<text x="225" y="105" style="font-size:12.5px">⑂ {r["forkCount"]}</text></g>')
    out.append("</svg>")
    return "\n".join(out)


def main():
    if sys.argv[1] == "--demo":
        user, out_dir = demo_data(), sys.argv[2]
    else:
        user, out_dir = fetch(sys.argv[1], os.environ["GITHUB_TOKEN"]), sys.argv[2]
    os.makedirs(out_dir, exist_ok=True)
    files = {"stats.svg": stats_card(user), "top-langs.svg": langs_card(user)}
    by_name = {r["name"]: r for r in user["repositories"]["nodes"]}
    for name in PINS:
        if name in by_name:                       # private or deleted repos are skipped, never broken
            files[f"pin-{name}.svg"] = pin_card(by_name[name])
        else:
            print(f"skip pin {name}: not a public repository", file=sys.stderr)
    # Separate query, isolated: if it fails only this card is skipped.
    from datetime import datetime, timezone
    try:
        repos = demo_recent() if sys.argv[1] == "--demo" else \
            fetch(sys.argv[1], os.environ["GITHUB_TOKEN"], RECENT_QUERY)["repositories"]["nodes"]
        files["recent.svg"] = recent_card(repos, datetime.now(timezone.utc))
    except Exception as e:                        # noqa: BLE001
        print(f"skip recent card: {e}", file=sys.stderr)
    for fn, svg in files.items():
        write_themed(os.path.join(out_dir, fn), svg)
    print("wrote", ", ".join(files))


if __name__ == "__main__":
    main()
