"""Animated system diagrams for the README. Writes assets/<name>.svg plus -light twins.

Usage:  python scripts/diagrams.py

Every diagram runs on one looping clock: packets travel edges and nodes light up
at fixed points in the cycle (SMIL keyTimes), so the sequence reads as one request
moving through the system. SMIL is used because CSS can't move along a path
reliably inside an <img>.
"""
import os
from html import escape

from theme import write_themed

ASSETS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets")
BG, SURF, BORDER, TEXT, MUTED = "#0D1117", "#161B22", "#30363D", "#C9D1D9", "#8B949E"
CYAN, PURPLE, GREEN, RED, AMBER = "#00D9FF", "#A371F7", "#7EE787", "#FF7B72", "#FFBD2E"
FONT = '"Segoe UI",Ubuntu,"Helvetica Neue",sans-serif'


class Diagram:
    def __init__(self, w, h, cycle, title, subtitle, label):
        self.w, self.h, self.c = w, h, cycle
        self.back, self.front = [], []          # edges/packets under nodes, nodes on top
        self.head = [
            f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{escape(label)}">',
            f"<title>{escape(label)}</title>",
            "<style>",
            f"text{{font-family:{FONT}}}",
            ".flow{stroke-dasharray:5 7;animation:flow 1s linear infinite}@keyframes flow{to{stroke-dashoffset:-12}}",
            ".sh{animation:sh 4s ease-in-out infinite}@keyframes sh{50%{stroke-opacity:.3}}",
            "</style>",
            f'<defs><linearGradient id="gb" x1="0" x2="1"><stop offset="0" stop-color="{CYAN}"/><stop offset="1" stop-color="{PURPLE}"/></linearGradient></defs>',
            f'<rect x="1" y="1" width="{w - 2}" height="{h - 2}" rx="12" fill="{BG}"/>',
            f'<rect class="sh" x="1" y="1" width="{w - 2}" height="{h - 2}" rx="12" fill="none" stroke="url(#gb)" stroke-width="2"/>',
            f'<text x="28" y="38" fill="{CYAN}" style="font-size:19px;font-weight:700">{escape(title)}</text>',
            f'<text x="28" y="59" fill="{MUTED}" style="font-size:12.5px">{escape(subtitle)}</text>',
        ]

    # --- timing helpers -------------------------------------------------
    def _f(self, t):
        return min(max(t / self.c, 0.0), 1.0)

    def _keys(self, pts):
        """Turn [(time, value), ...] into strictly increasing keyTimes/values spanning 0..1."""
        out, last = [], -1.0
        for t, v in pts:
            f = self._f(t)
            if f <= last:
                f = last + 0.0005
            out.append((min(f, 1.0), v))
            last = f
        if out[0][0] > 0:
            out.insert(0, (0.0, out[0][1]))
        if out[-1][0] < 1:
            out.append((1.0, out[-1][1]))
        return ";".join(f"{f:.4f}" for f, _ in out), ";".join(str(v) for _, v in out)

    # --- drawing --------------------------------------------------------
    def node(self, x, y, w, h, title, sub="", stroke=CYAN, lit=(), fill=SURF, size=13):
        """A box; `lit` is a list of times at which it flashes brighter."""
        g = [f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="9" fill="{fill}" stroke="{stroke}" stroke-width="1.4"/>']
        for t in lit:
            kt, vals = self._keys([(t - .01, 0), (t, 1), (t + .6, 0)])
            g.append(f'<rect x="{x - 3}" y="{y - 3}" width="{w + 6}" height="{h + 6}" rx="11" fill="none" stroke="{stroke}" '
                     f'stroke-width="2.5" opacity="0"><animate attributeName="opacity" dur="{self.c}s" repeatCount="indefinite" '
                     f'keyTimes="{kt}" values="{vals}"/></rect>')
        ty = y + h / 2 + (-3 if sub else 4.5)
        g.append(f'<text x="{x + w / 2}" y="{ty}" text-anchor="middle" fill="{TEXT}" style="font-size:{size}px;font-weight:600">{escape(title)}</text>')
        if sub:
            g.append(f'<text x="{x + w / 2}" y="{ty + 15}" text-anchor="middle" fill="{MUTED}" style="font-size:10.5px">{escape(sub)}</text>')
        self.front.append("".join(g))

    def edge(self, d, label=None, lx=0, ly=0, color=BORDER):
        self.back.append(f'<path class="flow" d="{d}" fill="none" stroke="{color}" stroke-width="1.6"/>')
        if label:
            self.front.append(f'<text x="{lx}" y="{ly}" text-anchor="middle" fill="{MUTED}" style="font-size:10.5px;font-style:italic">{escape(label)}</text>')

    def packet(self, d, t0, t1, color=CYAN, r=5):
        """A dot that travels path `d` between cycle times t0 and t1, invisible otherwise."""
        kt, kp = self._keys([(t0, 0), (t1, 1)])
        ot, ov = self._keys([(t0 - .01, 0), (t0, 1), (t1, 1), (t1 + .01, 0)])
        self.back.append(f'<circle r="{r}" fill="{color}" opacity="0">'
                         f'<animateMotion dur="{self.c}s" repeatCount="indefinite" path="{d}" calcMode="linear" keyPoints="{kp}" keyTimes="{kt}"/>'
                         f'<animate attributeName="opacity" dur="{self.c}s" repeatCount="indefinite" keyTimes="{ot}" values="{ov}"/></circle>')

    def tag(self, x, y, text, t, color=GREEN):
        """A short label that pops in at time t and fades with the cycle."""
        kt, vals = self._keys([(t - .01, 0), (t, 1), (self.c - .6, 1), (self.c - .3, 0)])
        self.front.append(f'<text x="{x}" y="{y}" text-anchor="middle" fill="{color}" style="font-size:11.5px;font-weight:700" opacity="0">'
                          f'{escape(text)}<animate attributeName="opacity" dur="{self.c}s" repeatCount="indefinite" keyTimes="{kt}" values="{vals}"/></text>')

    def raw(self, s, front=True):
        (self.front if front else self.back).append(s)

    def svg(self, footer=None):
        tail = []
        if footer:
            tail.append(f'<text x="28" y="{self.h - 18}" fill="{MUTED}" style="font-size:12px">{footer}</text>')
        return "\n".join(self.head + self.back + self.front + tail + ["</svg>"])


def line(x1, y1, x2, y2):
    return f"M{x1},{y1} L{x2},{y2}"


# ---------------------------------------------------------------------------
def tournament():
    d = Diagram(900, 340, 8.0, "🏆 Tournament Tracker · how a live update reaches 200+ fans",
                "Next.js · Firebase Auth · Firestore snapshot listeners · Excel bulk ingest",
                "Tournament Tracker architecture: admin update passes RBAC, lands in Firestore, fans out to live clients")
    # left: writers
    d.node(28, 95, 170, 56, "Admin command center", "score · broadcast · season", lit=[0.3])
    d.node(28, 215, 170, 56, "Excel bulk ingest", "admin bulk upload", stroke=AMBER, lit=[4.6])
    # middle: gate and store
    d.node(262, 150, 165, 60, "Firebase Auth", "3-tier RBAC rules", stroke=PURPLE, lit=[1.3, 5.6])
    d.node(492, 150, 150, 60, "Cloud Firestore", "matches · seasons", lit=[2.2, 6.5])
    d.node(492, 262, 150, 46, "Audit log", "every admin action", stroke=GREEN, lit=[3.0, 7.2])
    # right: live clients
    clients = [("Fan · phone", 82), ("Fan · browser", 134), ("Team · phone", 186), ("200+ concurrent users", 238)]
    for name, y in clients:
        d.node(712, y, 160, 40, name, "onSnapshot listener", size=12, lit=[3.3])
    e_admin, e_xl = line(198, 123, 262, 170), line(198, 243, 262, 192)
    e_auth = line(427, 180, 492, 180)
    e_audit = line(567, 210, 567, 262)
    d.edge(e_admin); d.edge(e_xl); d.edge(e_auth, "rules ✓", 459, 172); d.edge(e_audit)
    fan = [f"M642,180 C680,180 676,{y + 20} 712,{y + 20}" for _, y in clients]
    for f in fan:
        d.edge(f)
    # sequence: admin write -> RBAC -> Firestore -> audit + fan-out
    d.packet(e_admin, .3, 1.3)
    d.packet(e_auth, 1.3, 2.2)
    d.packet(e_audit, 2.2, 3.0, GREEN, 4)
    for f in fan:
        d.packet(f, 2.3, 3.3)
    d.tag(792, 72, "live update", 3.3)
    # bulk ingest takes the same gate
    d.packet(e_xl, 4.6, 5.6, AMBER)
    d.packet(e_auth, 5.6, 6.5, AMBER)
    d.packet(e_audit, 6.5, 7.2, GREEN, 4)
    d.tag(345, 136, "denied unless tier allows", 1.3, PURPLE)
    return d.svg("Writes pass Firestore security rules first; reads stream to every open client through snapshot listeners.")


def tesseract():
    d = Diagram(900, 360, 8.5, "🧠 Tesseract · one voice request through the stack",
                "Tauri (Rust) desktop shell · React UI · Python sidecar over IPC · OpenRouter LLMs",
                "Tesseract architecture: voice input through React, Rust core and IPC to a Python sidecar and its tools")
    d.node(25, 160, 120, 56, "🎙 You", "voice or text", stroke=PURPLE, lit=[.3])
    d.node(185, 160, 140, 56, "React UI", "Tauri webview", lit=[1.0, 7.4])
    d.node(365, 160, 140, 56, "Rust core", "Tauri commands", lit=[1.7])
    d.node(545, 160, 140, 56, "Python sidecar", "agent loop", stroke=PURPLE, lit=[2.5, 4.4, 5.6])
    tools = [("Local speech", "speech processing", 80, 2.9), ("LLM · OpenRouter", "API-key access", 160, 3.6),
             ("Automation tools", "browser · desktop · docs", 240, 5.0)]
    for name, sub, y, t in tools:
        d.node(728, y, 150, 52, name, sub, stroke=GREEN, lit=[t])
    e1, e2, e3 = line(145, 188, 185, 188), line(325, 188, 365, 188), line(505, 188, 545, 188)
    d.edge(e1); d.edge(e2, "invoke", 345, 180); d.edge(e3, "IPC", 525, 180)
    outs = {y: f"M685,188 C708,188 705,{y + 26} 728,{y + 26}" for _, _, y, _ in tools}
    for p in outs.values():
        d.edge(p)
    back = "M615,216 C615,300 255,300 255,216"
    d.edge(back, "response streamed back", 435, 292, PURPLE)
    d.packet(e1, .3, 1.0, PURPLE)
    d.packet(e2, 1.0, 1.7)
    d.packet(e3, 1.7, 2.5)
    d.packet(outs[80], 2.5, 2.9, GREEN, 4)          # transcribe
    d.packet(outs[160], 3.0, 3.6, GREEN, 4)         # reason
    d.packet(outs[160].replace("M685,188 C708,188 705,186 728,186", "M728,186 C705,186 708,188 685,188"), 3.7, 4.4, CYAN, 4)
    d.packet(outs[240], 4.5, 5.0, GREEN, 4)         # act
    d.packet(back, 5.8, 7.4, PURPLE)
    d.tag(803, 70, "transcribe", 2.9); d.tag(803, 150, "reason", 3.6); d.tag(803, 312, "act", 5.0)
    return d.svg("Frontend, native shell and Python services are bridged through IPC and tool orchestration.")


def nomura():
    d = Diagram(900, 330, 7.0, "🏦 Nomura · Excel → DB pipeline that replaced a manual process",
                "Spring Boot · Apache POI · Java Streams · SQL · Jenkins CI/CD · Autosys",
                "Nomura pipeline: Autosys triggers a Spring Boot job that parses Excel and loads the database")
    # Autosys clock with a sweeping hand
    cx, cy = 70, 180
    d.raw(f'<circle cx="{cx}" cy="{cy}" r="30" fill="{SURF}" stroke="{AMBER}" stroke-width="1.6"/>'
          f'<line x1="{cx}" y1="{cy}" x2="{cx}" y2="{cy - 21}" stroke="{AMBER}" stroke-width="2.5" stroke-linecap="round">'
          f'<animateTransform attributeName="transform" type="rotate" from="0 {cx} {cy}" to="360 {cx} {cy}" dur="{d.c}s" repeatCount="indefinite"/></line>'
          f'<circle cx="{cx}" cy="{cy}" r="3" fill="{AMBER}"/>'
          f'<text x="{cx}" y="{cy + 48}" text-anchor="middle" fill="{TEXT}" style="font-size:12px;font-weight:600">Autosys</text>'
          f'<text x="{cx}" y="{cy + 62}" text-anchor="middle" fill="{MUTED}" style="font-size:10.5px">scheduled batch</text>')
    stages = [("Excel files", "finance inputs", AMBER), ("Apache POI", "parse sheets", CYAN), ("Java Streams", "transform rows", CYAN),
              ("Spring Boot", "load service", PURPLE), ("SQL DB", "budget data", GREEN), ("Email", "run report", GREEN)]
    x, bw, gap = 130, 112, 16
    xs = []
    for i, (name, sub, col) in enumerate(stages):
        t = 0.4 + i * 0.75
        d.node(x, 152, bw, 56, name, sub, stroke=col, lit=[t + .3])
        xs.append(x)
        x += bw + gap
    d.edge(line(100, 180, 130, 180))
    for a, b in zip(xs, xs[1:]):
        d.edge(line(a + bw, 180, b, 180))
    # rows of data flow through the pipeline, a few at a time
    full = f"M100,180 L{xs[-1]},180"
    for k in range(4):
        d.packet(full, 0.4 + k * 0.18, 0.4 + k * 0.18 + 4.1, CYAN if k % 2 else GREEN, 4)
    # Jenkins deploys the service
    sb = xs[3]
    d.node(sb - 20, 76, bw + 40, 42, "Jenkins CI/CD", "deploy → UAT batch server", stroke=RED, size=12, lit=[.2])
    dep = line(sb + bw / 2, 118, sb + bw / 2, 152)
    d.edge(dep); d.packet(dep, .2, .6, RED, 4)
    # manual effort bar shrinks to zero
    d.raw(f'<text x="130" y="258" fill="{TEXT}" style="font-size:12px;font-weight:600">Manual effort</text>'
          f'<rect x="230" y="248" width="400" height="12" rx="6" fill="{BORDER}"/>'
          f'<rect x="230" y="248" width="400" height="12" rx="6" fill="{RED}">'
          f'<animate attributeName="width" dur="{d.c}s" repeatCount="indefinite" keyTimes="0;.08;.7;1" values="400;400;0;0"/></rect>'
          f'<text x="645" y="258" fill="{MUTED}" style="font-size:12px">100% → 0%</text>')
    return d.svg("Deployed via Jenkins CI/CD to the UAT batch server; Autosys schedules each run and emails the result.")


def messaging():
    d = Diagram(900, 340, 8.0, "📡 Currently learning · log vs. queue",
                "Kafka keeps an ordered log consumers read by offset · RabbitMQ routes messages to queues and removes them on ack",
                "Kafka partitions with consumer offsets compared with RabbitMQ exchange routing")
    d.raw(f'<line x1="450" y1="80" x2="450" y2="300" stroke="{BORDER}" stroke-dasharray="4 6"/>')
    # Kafka: 3 partitions, messages append and stay; consumer offset trails the head
    d.raw(f'<text x="40" y="98" fill="{TEXT}" style="font-size:14px;font-weight:700">Kafka</text>')
    d.node(30, 175, 80, 44, "Producer", stroke=PURPLE, size=12)
    for p in range(3):
        y = 120 + p * 55
        d.raw(f'<text x="128" y="{y + 18}" fill="{MUTED}" style="font-size:10.5px">P{p}</text>')
        for s in range(10):
            x = 150 + s * 24
            t = 0.4 + s * 0.6 + p * 0.2
            kt, v = d._keys([(t - .01, 0), (t, 1), (d.c - .4, 1), (d.c - .2, 0)])
            d.raw(f'<rect x="{x}" y="{y}" width="20" height="24" rx="3" fill="{CYAN}" fill-opacity=".75" opacity="0">'
                  f'<animate attributeName="opacity" dur="{d.c}s" repeatCount="indefinite" keyTimes="{kt}" values="{v}"/></rect>'
                  f'<text x="{x + 10}" y="{y + 16}" text-anchor="middle" fill="{BG}" style="font-size:10px;font-weight:700" opacity="0">{s}'
                  f'<animate attributeName="opacity" dur="{d.c}s" repeatCount="indefinite" keyTimes="{kt}" values="{v}"/></text>')
        # consumer offset marker lags the writes: reading never deletes
        mx0, mx1 = 160, 160 + 7 * 24
        d.raw(f'<path d="M0,0 L-6,-9 L6,-9 Z" fill="{GREEN}"><animateMotion dur="{d.c}s" repeatCount="indefinite" '
              f'path="M{mx0},{y - 2} L{mx1},{y - 2}" keyPoints="0;0;1;1" keyTimes="0;.2;.92;1" calcMode="linear"/></path>')
        d.edge(f"M110,197 C125,197 125,{y + 12} 148,{y + 12}")
    d.raw(f'<text x="150" y="300" fill="{GREEN}" style="font-size:11px">▼ consumer-group offsets: messages stay, readers move</text>')
    # RabbitMQ: exchange routes by key to two queues; consumers take messages off
    d.raw(f'<text x="478" y="98" fill="{TEXT}" style="font-size:14px;font-weight:700">RabbitMQ</text>')
    d.node(470, 175, 80, 44, "Producer", stroke=PURPLE, size=12)
    d.node(585, 170, 92, 54, "Exchange", "direct · by key", stroke=AMBER, size=12)
    qa, qb = (712, 118), (712, 236)
    d.node(qa[0], qa[1], 96, 40, "queue: orders", stroke=CYAN, size=11)
    d.node(qb[0], qb[1], 96, 40, "queue: emails", stroke=RED, size=11)
    d.node(826, 118, 56, 40, "worker", stroke=GREEN, size=11)
    d.node(826, 236, 56, 40, "worker", stroke=GREEN, size=11)
    e_in = line(550, 197, 585, 197)
    ra, rb = "M677,197 C695,197 690,138 712,138", "M677,197 C695,197 690,256 712,256"
    ca, cb = line(808, 138, 826, 138), line(808, 256, 826, 256)
    for e in (e_in, ra, rb, ca, cb):
        d.edge(e)
    for k, (route, cons, col) in enumerate([(ra, ca, CYAN), (rb, cb, RED), (ra, ca, CYAN), (rb, cb, RED)]):
        t = 0.5 + k * 1.7
        d.packet(e_in, t, t + .5, col, 5)
        d.packet(route, t + .5, t + 1.1, col, 5)
        d.packet(cons, t + 1.1, t + 1.5, col, 5)        # acked: gone after the worker takes it
    d.raw(f'<text x="478" y="300" fill="{RED}" style="font-size:11px">▶ routed by key, removed from the queue once acked</text>')
    return d.svg()


def marquee():
    techs = [("Java", "#B07219"), ("Spring Boot", "#6DB33F"), ("Python", "#3572A5"), ("TypeScript", "#3178C6"),
             ("React", "#61DAFB"), ("Next.js", "#C9D1D9"), ("Rust", "#DEA584"), ("Tauri", "#FFC131"),
             ("Node.js", "#339933"), ("Flask", "#C9D1D9"), ("PostgreSQL", "#336791"), ("MySQL", "#4479A1"),
             ("MongoDB", "#47A248"), ("Firestore", "#FFCA28"), ("Docker", "#2496ED"), ("Kubernetes", "#326CE5"),
             ("Jenkins", "#D24939"), ("GitLab", "#FC6D26"), ("JUnit", "#25A162"), ("SonarQube", "#4E9BCD")]
    w, h = 900, 64
    pills, x = [], 0
    for name, col in techs:
        pw = len(name) * 7.4 + 34
        pills.append(f'<g transform="translate({x:.1f},0)"><rect y="16" width="{pw:.1f}" height="32" rx="16" fill="{SURF}" stroke="{col}" stroke-opacity=".7"/>'
                     f'<circle cx="16" cy="32" r="5" fill="{col}"/><text x="27" y="37" fill="{TEXT}" style="font-size:13px;font-weight:600">{escape(name)}</text></g>')
        x += pw + 12
    row = "".join(pills)
    span = x
    svg = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="Scrolling list of technologies">',
           "<style>",
           f"text{{font-family:{FONT}}}",
           f".m{{animation:m {span / 45:.1f}s linear infinite}}@keyframes m{{to{{transform:translateX(-{span:.1f}px)}}}}",
           "</style>",
           '<defs><linearGradient id="fd" x1="0" x2="1"><stop offset="0" stop-color="#0D1117"/><stop offset=".06" stop-color="#0D1117" stop-opacity="0"/>'
           '<stop offset=".94" stop-color="#0D1117" stop-opacity="0"/><stop offset="1" stop-color="#0D1117"/></linearGradient></defs>',
           f'<rect width="{w}" height="{h}" rx="12" fill="{BG}"/>',
           f'<g class="m"><g>{row}</g><g transform="translate({span:.1f},0)">{row}</g></g>',   # two copies for a seamless loop
           f'<rect width="{w}" height="{h}" rx="12" fill="url(#fd)"/>',
           "</svg>"]
    return "\n".join(svg)


if __name__ == "__main__":
    for name, fn in [("tournament-arch", tournament), ("tesseract-arch", tesseract), ("nomura-pipeline", nomura),
                     ("messaging", messaging), ("tech-marquee", marquee)]:
        print("wrote", write_themed(os.path.join(ASSETS, f"{name}.svg"), fn()))
