# Generates assets/terminal.svg, assets/divider.svg and assets/modelpassport.svg
from html import escape
import os
import sys
OUT = os.path.dirname(os.path.abspath(__file__)) + "/"
sys.path.insert(0, os.path.join(OUT, "..", "scripts"))
from theme import write_themed  # noqa: E402

# ---------- terminal ----------
lines = [
  ("prompt", "whoami"),
  ("out",    "dhrishit-seal :: MSc Computer Science @ University College Dublin  (Dublin, IE)"),
  ("prompt", "cat education.log"),
  ("ok",     "[2026-09 → 2027-08]  MSc CS (Negotiated Learning)  @ UCD"),
  ("ok",     "[2022-10 → 2026-05]  B.Tech CSE (Health Informatics) @ VIT Bhopal  · CGPA 8.25"),
  ("prompt", "cat experience.log"),
  ("ok",     "[2025-08 → 2026-01]  SDE Intern @ Nomura    — Spring Boot · Jenkins CI/CD · Autosys · JUnit"),
  ("ok",     "[2024-10 → 2025-01]  SDE Intern @ Reliance  — DSFA · Hurst exponent · 390K-sample OP/PV logs"),
  ("prompt", "cat research.bib | head -1"),
  ("out",    "IEEE Xplore :: ViT vs CNN for retinal disease detection (CNV, DME, Drusen) on OCT"),
  ("prompt", "cat achievements.log"),
  ("ok",     "[2026-11]  ModelPassport :: EXL x UCD Data & AI Hackathon 2026 — Finale"),
  ("prompt", "echo $STATUS"),
  ("hl",     "open_to=[SWE-intern, SDE-intern]  from=2027-05  mode=[remote, on-site:IE/Dublin]  ✔"),
]
W, LH, TOP, LEFT, CW = 860, 24, 64, 24, 8.6
H = TOP + LH * len(lines) + 14
CYCLE = 26.0
colors = {"prompt": "#C9D1D9", "out": "#8B949E", "ok": "#7EE787", "hl": "#00D9FF"}

css, body = [], []
t = 0.6
for i, (kind, txt) in enumerate(lines):
    y = TOP + i * LH
    typed = kind == "prompt"
    n = len(txt)
    dur = n * 0.045 if typed else 0.35
    start, end = t / CYCLE * 100, (t + dur) / CYCLE * 100
    css.append(f".l{i}{{animation:l{i} {CYCLE}s {'steps(%d)' % n if typed else 'ease-out'} infinite}}"
               f"@keyframes l{i}{{0%,{start:.2f}%{{clip-path:inset(0 100% 0 0);opacity:{1 if typed else 0}}}"
               f"{end:.2f}%,96%{{clip-path:inset(0 0 0 0);opacity:1}}100%{{clip-path:inset(0 0 0 0);opacity:0}}}}")
    t += dur + (0.25 if typed else 0.15)
    if kind == "prompt":
        body.append(f'<text class="l{i}" x="{LEFT}" y="{y}"><tspan fill="#FF7B72">dhrishit</tspan>'
                    f'<tspan fill="#8B949E">@</tspan><tspan fill="#D2A8FF">ucd</tspan>'
                    f'<tspan fill="#8B949E">:~$ </tspan><tspan fill="{colors[kind]}">{escape(txt)}</tspan></text>')
    else:
        body.append(f'<text class="l{i}" x="{LEFT}" y="{y}" fill="{colors[kind]}">{escape(txt)}</text>')

last_y = TOP + (len(lines) - 1) * LH
cursor_x = LEFT + len(lines[-1][1]) * CW + 8
appear = t / CYCLE * 100
css.append(f".cur{{animation:blink 1s steps(1) infinite,show {CYCLE}s linear infinite}}"
           "@keyframes blink{50%{fill-opacity:0}}"
           f"@keyframes show{{0%,{appear:.2f}%{{opacity:0}}{appear+0.1:.2f}%,96%{{opacity:1}}100%{{opacity:0}}}}")

svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="Animated terminal introducing Dhrishit Seal">
<title>dhrishit@ucd — zsh</title>
<style>
text{{font-family:"SFMono-Regular",Consolas,"Liberation Mono",Menlo,monospace;font-size:14px;white-space:pre}}
.glow{{animation:glow 4s ease-in-out infinite}}@keyframes glow{{50%{{stroke-opacity:.25}}}}
.scan{{animation:scan 6s linear infinite}}@keyframes scan{{from{{transform:translateY(-40px)}}to{{transform:translateY({H}px)}}}}
{chr(10).join(css)}
</style>
<defs>
<linearGradient id="bd" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#00D9FF"/><stop offset="1" stop-color="#A371F7"/></linearGradient>
<linearGradient id="sc" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#00D9FF" stop-opacity="0"/><stop offset=".5" stop-color="#00D9FF" stop-opacity=".06"/><stop offset="1" stop-color="#00D9FF" stop-opacity="0"/></linearGradient>
<clipPath id="win"><rect x="1" y="1" width="{W-2}" height="{H-2}" rx="12"/></clipPath>
</defs>
<rect x="1" y="1" width="{W-2}" height="{H-2}" rx="12" fill="#0D1117"/>
<rect class="glow" x="1" y="1" width="{W-2}" height="{H-2}" rx="12" fill="none" stroke="url(#bd)" stroke-width="2"/>
<rect x="1" y="1" width="{W-2}" height="34" rx="12" fill="#161B22"/><rect x="1" y="24" width="{W-2}" height="11" fill="#161B22"/>
<circle cx="22" cy="18" r="6" fill="#FF5F56"/><circle cx="42" cy="18" r="6" fill="#FFBD2E"/><circle cx="62" cy="18" r="6" fill="#27C93F"/>
<text x="{W/2}" y="22" fill="#8B949E" text-anchor="middle" style="font-size:12px">dhrishit@ucd: ~ — zsh</text>
{chr(10).join(body)}
<rect class="cur" x="{cursor_x:.0f}" y="{last_y-14}" width="9" height="17" fill="#00D9FF"/>
<g clip-path="url(#win)"><rect class="scan" x="0" y="0" width="{W}" height="40" fill="url(#sc)"/></g>
</svg>
'''
write_themed(OUT + "terminal.svg", svg)

# ---------- divider ----------
div = '''<svg xmlns="http://www.w3.org/2000/svg" width="900" height="14" viewBox="0 0 900 14" role="img" aria-label="divider">
<defs>
<linearGradient id="g" x1="0" x2="900" gradientUnits="userSpaceOnUse" spreadMethod="repeat">
<stop offset="0" stop-color="#0D1117" stop-opacity="0"/><stop offset=".25" stop-color="#00D9FF"/>
<stop offset=".5" stop-color="#A371F7"/><stop offset=".75" stop-color="#00D9FF"/><stop offset="1" stop-color="#0D1117" stop-opacity="0"/>
<animateTransform attributeName="gradientTransform" type="translate" from="0 0" to="900 0" dur="5s" repeatCount="indefinite"/>
</linearGradient>
<radialGradient id="dot"><stop offset="0" stop-color="#fff"/><stop offset=".35" stop-color="#00D9FF"/><stop offset="1" stop-color="#00D9FF" stop-opacity="0"/></radialGradient>
</defs>
<rect x="0" y="6" width="900" height="2" rx="1" fill="url(#g)"/>
<circle cy="7" r="7" fill="url(#dot)"><animate attributeName="cx" values="-10;910" dur="3.5s" repeatCount="indefinite"/></circle>
</svg>
'''
write_themed(OUT + "divider.svg", div)
print("ok", H, t)

# ---------- ModelPassport pipeline ----------
# Legacy model -> five evidence stages (each behind a human sign-off gate) -> parity certificate.
stages = ["Inventory", "Cited docs", "Python rebuild", "Validation", "Monitoring"]
PW, PH, PCYCLE = 900, 250, 9.0
NY, NW, NH = 140, 112, 46
x0, xs = 142, 124                                     # first stage x, spacing between stages
nodes = [(30, "Legacy model", "SAS · R · Python", "#FF7B72")]
nodes += [(x0 + i * xs, st, f"stage {i + 1}", "#00D9FF") for i, st in enumerate(stages)]
cert_x = x0 + len(stages) * xs
p = []
for i, (x, name, sub, col) in enumerate(nodes):
    w = NW if i else 100
    lit = 0.6 + i * 1.05                              # when the travelling packet reaches this node
    pct = lit / PCYCLE * 100
    p.append(f'<g style="animation:n{i} {PCYCLE}s linear infinite">'
             f'<rect x="{x}" y="{NY - NH / 2}" width="{w}" height="{NH}" rx="9" fill="#161B22" stroke="{col}" stroke-width="1.5"/>'
             f'<text x="{x + w / 2}" y="{NY - 2}" text-anchor="middle" fill="#C9D1D9" style="font-size:13px;font-weight:600">{name}</text>'
             f'<text x="{x + w / 2}" y="{NY + 14}" text-anchor="middle" fill="#8B949E" style="font-size:10.5px">{sub}</text></g>')
    p.append(f"<style>@keyframes n{i}{{0%,{max(pct - .1, 0):.2f}%{{opacity:.35}}{pct:.2f}%,92%{{opacity:1}}100%{{opacity:.35}}}}</style>")
    if i:                                             # human sign-off gate in front of every stage
        gx = x - 10
        p.append(f'<g style="animation:n{i} {PCYCLE}s linear infinite"><circle cx="{gx}" cy="{NY - 36}" r="9" fill="#0D1117" stroke="#7EE787"/>'
                 f'<text x="{gx}" y="{NY - 32}" text-anchor="middle" fill="#7EE787" style="font-size:11px">✓</text></g>')
cert_lit = (0.6 + len(nodes) * 1.05) / PCYCLE * 100
p.append(f'<g style="animation:cert {PCYCLE}s ease-out infinite;transform-origin:{cert_x + 50}px {NY}px">'
         f'<rect x="{cert_x}" y="{NY - 34}" width="100" height="68" rx="10" fill="#0D2137" stroke="#A371F7" stroke-width="2"/>'
         f'<text x="{cert_x + 50}" y="{NY - 8}" text-anchor="middle" fill="#D2A8FF" style="font-size:12.5px;font-weight:700">Parity</text>'
         f'<text x="{cert_x + 50}" y="{NY + 8}" text-anchor="middle" fill="#D2A8FF" style="font-size:12.5px;font-weight:700">certificate</text>'
         f'<text x="{cert_x + 50}" y="{NY + 25}" text-anchor="middle" fill="#A371F7" style="font-size:12px;letter-spacing:2px">★★★★</text></g>'
         f"<style>@keyframes cert{{0%,{cert_lit - .1:.2f}%{{opacity:.3;transform:scale(.92)}}{cert_lit + 3:.2f}%{{opacity:1;transform:scale(1.06)}}"
         f"{cert_lit + 6:.2f}%,92%{{opacity:1;transform:scale(1)}}100%{{opacity:.3;transform:scale(.92)}}}}</style>")
track_end = cert_x
travel = (len(nodes) * 1.05) / PCYCLE                 # fraction of the cycle the packet spends moving
packet = (f'<circle r="6" fill="#00D9FF" cy="{NY}"><animate attributeName="cx" dur="{PCYCLE}s" repeatCount="indefinite" '
          f'keyTimes="0;{0.6 / PCYCLE:.3f};{0.6 / PCYCLE + travel:.3f};1" values="80;80;{track_end};{track_end}"/>'
          f'<animate attributeName="opacity" dur="{PCYCLE}s" repeatCount="indefinite" '
          f'keyTimes="0;{0.6 / PCYCLE:.3f};{0.6 / PCYCLE + travel:.3f};{0.6 / PCYCLE + travel + .01:.3f};1" values="0;1;1;0;0"/></circle>')
mp = f"""<svg xmlns="http://www.w3.org/2000/svg" width="{PW}" height="{PH}" viewBox="0 0 {PW} {PH}" role="img" aria-label="ModelPassport: legacy model to parity certificate pipeline">
<title>ModelPassport — EXL x UCD Data and AI Hackathon 2026</title>
<style>
text{{font-family:"Segoe UI",Ubuntu,"Helvetica Neue",sans-serif}}
.flow{{stroke-dasharray:6 8;animation:flow 1s linear infinite}}@keyframes flow{{to{{stroke-dashoffset:-14}}}}
.sh{{animation:sh 4s ease-in-out infinite}}@keyframes sh{{50%{{stroke-opacity:.3}}}}
</style>
<defs><linearGradient id="mb" x1="0" x2="1"><stop offset="0" stop-color="#00D9FF"/><stop offset="1" stop-color="#A371F7"/></linearGradient></defs>
<rect x="1" y="1" width="{PW - 2}" height="{PH - 2}" rx="12" fill="#0D1117"/>
<rect class="sh" x="1" y="1" width="{PW - 2}" height="{PH - 2}" rx="12" fill="none" stroke="url(#mb)" stroke-width="2"/>
<text x="30" y="40" fill="#00D9FF" style="font-size:20px;font-weight:700">🏆 ModelPassport</text>
<text x="30" y="62" fill="#8B949E" style="font-size:13px">EXL x UCD Data &amp; AI Hackathon 2026 · Finale · agentic model-risk platform, human sign-off at every gate</text>
<line class="flow" x1="80" y1="{NY}" x2="{track_end}" y2="{NY}" stroke="#30363D" stroke-width="2"/>
{chr(10).join(p)}
{packet}
<text x="30" y="{PH - 22}" fill="#8B949E" style="font-size:12px">Owned the <tspan fill="#7EE787" font-family="monospace">redev_engine</tspan> service, which produces a four-level parity certificate against legacy outputs.</text>
</svg>
"""
write_themed(OUT + "modelpassport.svg", mp)
