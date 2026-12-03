"""Render a Pac-Man that eats the contribution calendar, from the GitHub GraphQL API.

Usage:  GITHUB_TOKEN=... python scripts/pacman.py <login> <out.svg>
        python scripts/pacman.py --demo <out.svg>          (random data, no network)

Pac-Man sweeps the grid row by row (a boustrophedon path), and each non-empty
cell dims the moment he reaches it. All motion is SMIL, so it plays inside <img>.
"""
import json
import os
import random
import sys
import urllib.request

from theme import write_themed

QUERY = """query($login: String!) {
  user(login: $login) {
    contributionsCollection {
      contributionCalendar { weeks { contributionDays { contributionCount weekday } } }
    }
  }
}"""

CELL, GAP, PAD_X, PAD_Y = 12, 3, 20, 20
STEP = CELL + GAP
PER_CELL = 0.055                       # seconds Pac-Man spends crossing one cell
PAUSE = 2.0                            # full board shown again before the next lap
LEVELS = ["#161B22", "#0E4429", "#006D32", "#26A641", "#39D353"]   # GitHub dark greens


def fetch(login, token):
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=json.dumps({"query": QUERY, "variables": {"login": login}}).encode(),
        headers={"Authorization": f"bearer {token}", "Content-Type": "application/json"},
    )
    with urllib.request.urlopen(req, timeout=30) as r:
        body = json.load(r)
    if "errors" in body:
        raise SystemExit(f"GraphQL error: {body['errors']}")
    weeks = body["data"]["user"]["contributionsCollection"]["contributionCalendar"]["weeks"]
    return [{d["weekday"]: d["contributionCount"] for d in w["contributionDays"]} for w in weeks]


def demo():
    return [{d: random.choice([0, 0, 0, 1, 2, 4, 7]) for d in range(7)} for _ in range(53)]


def level(count, cuts):
    if count == 0:
        return 0
    return 1 + sum(count > c for c in cuts)


def render(weeks):
    counts = sorted(c for w in weeks for c in w.values() if c)
    # quartile cut points over non-zero days, like GitHub's own calendar
    cuts = [counts[len(counts) * q // 4] for q in (1, 2, 3)] if counts else [1, 2, 3]
    cols = len(weeks)
    W, H = PAD_X * 2 + cols * STEP, PAD_Y * 2 + 7 * STEP + 18

    # serpentine order: row 0 left->right, row 1 right->left, ...
    order = [(c if r % 2 == 0 else cols - 1 - c, r) for r in range(7) for c in range(cols)]
    lap = len(order) * PER_CELL
    total = lap + PAUSE
    centre = lambda c, r: (PAD_X + c * STEP + CELL / 2, PAD_Y + r * STEP + CELL / 2)
    pts = [centre(c, r) for c, r in order]
    path = "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in pts)
    reach = {cell: i * PER_CELL for i, cell in enumerate(order)}

    out = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" '
           'role="img" aria-label="Pac-Man eating the contribution graph">',
           "<style>text{font-family:\"Segoe UI\",Ubuntu,sans-serif;font-size:11px;fill:#8B949E}</style>",
           f'<rect width="{W}" height="{H}" rx="10" fill="#0D1117"/>']
    for c, w in enumerate(weeks):
        for r in range(7):
            n = w.get(r)
            if n is None:                              # days that haven't happened yet
                continue
            lv = level(n, cuts)
            x, y = PAD_X + c * STEP, PAD_Y + r * STEP
            cell = f'<rect x="{x}" y="{y}" width="{CELL}" height="{CELL}" rx="2.5" fill="{LEVELS[lv]}"'
            if lv:
                f = reach[(c, r)] / total
                cell += (f'><animate attributeName="fill-opacity" values="1;.12" keyTimes="0;{f:.4f}" '
                         f'calcMode="discrete" dur="{total:.2f}s" repeatCount="indefinite"/></rect>')
            else:
                cell += "/>"
            out.append(cell)

    lap_f = lap / total
    motion = (f'<animateMotion dur="{total:.2f}s" repeatCount="indefinite" rotate="auto" calcMode="linear" '
              f'keyPoints="0;1;1" keyTimes="0;{lap_f:.4f};1" path="{path}"{{begin}}/>')
    # Pac-Man: a circle with a wedge mouth that chomps by morphing between two paths
    out.append('<g>'
               '<path fill="#FFD33D" d="M0,0 L7,-4 A8,8 0 1,0 7,4 Z">'
               '<animate attributeName="d" dur=".25s" repeatCount="indefinite" '
               'values="M0,0 L7,-4 A8,8 0 1,0 7,4 Z;M0,0 L8,-0.5 A8,8 0 1,0 8,0.5 Z;M0,0 L7,-4 A8,8 0 1,0 7,4 Z"/></path>'
               + motion.replace("{begin}", "") + "</g>")
    # ghost trails a few cells behind; hidden until it has entered the board
    lag = 14 * PER_CELL
    out.append(f'<g opacity="0"><set attributeName="opacity" to="1" begin="{lag:.2f}s"/>'
               '<path fill="#FF7B72" d="M-7,7 L-7,-1 A7,7 0 0,1 7,-1 L7,7 L4.7,4.5 L2.3,7 L0,4.5 L-2.3,7 L-4.7,4.5 Z"/>'
               '<circle cx="-2.6" cy="-1.5" r="2" fill="#fff"/><circle cx="2.6" cy="-1.5" r="2" fill="#fff"/>'
               + motion.replace("{begin}", f' begin="{lag:.2f}s"').replace('rotate="auto" ', "") + "</g>")
    out.append(f'<text x="{PAD_X}" y="{H - 12}">Each dimmed square is a day with contributions. Refreshed every 12h.</text>')
    out.append("</svg>")
    return "\n".join(out)


if __name__ == "__main__":
    if sys.argv[1] == "--demo":
        weeks, out_path = demo(), sys.argv[2]
    else:
        weeks, out_path = fetch(sys.argv[1], os.environ["GITHUB_TOKEN"]), sys.argv[2]
    os.makedirs(os.path.dirname(out_path) or ".", exist_ok=True)
    print("wrote", write_themed(out_path, render(weeks)))
