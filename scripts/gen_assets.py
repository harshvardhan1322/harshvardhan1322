"""Generate themed SVG artwork for the GitHub profile README.

Usage (from the profile folder):
    python3 scripts/gen_assets.py

Writes all SVGs into the assets/ folder next to README.md. Edit the text and
colours below (header, section titles, project cards, footer), then re-run.
"""
import os
import sys
import textwrap
from xml.sax.saxutils import escape

OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "assets")
os.makedirs(OUT, exist_ok=True)

SANS = "'Segoe UI', -apple-system, BlinkMacSystemFont, Helvetica, Arial, sans-serif"
MONO = "'SFMono-Regular', Consolas, 'Liberation Mono', Menlo, monospace"

BG_DEFS = """
    <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="#070b1a"/>
      <stop offset="55%" stop-color="#0d1330"/>
      <stop offset="100%" stop-color="#0a1a2e"/>
    </linearGradient>
    <linearGradient id="accent" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#818cf8"/>
      <stop offset="50%" stop-color="#a78bfa"/>
      <stop offset="100%" stop-color="#22d3ee"/>
    </linearGradient>
    <filter id="blur" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur stdDeviation="40"/>
    </filter>
    <pattern id="grid" width="40" height="40" patternUnits="userSpaceOnUse">
      <path d="M40 0H0V40" fill="none" stroke="#ffffff" stroke-opacity="0.045" stroke-width="1"/>
    </pattern>
"""


def write(name, svg):
    with open(os.path.join(OUT, name), "w") as f:
        f.write(svg.strip() + "\n")


# ---------------------------------------------------------------- header
stars = []
import random
random.seed(7)
for i in range(38):
    x, y = random.randint(10, 1190), random.randint(10, 330)
    r = random.choice([1, 1, 1.4, 1.8])
    d = round(random.uniform(2, 5), 1)
    b = round(random.uniform(0, 4), 1)
    stars.append(
        f'<circle cx="{x}" cy="{y}" r="{r}" fill="#c7d2fe" class="tw" '
        f'style="animation-duration:{d}s;animation-delay:{b}s"/>'
    )

header = f"""
<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="340" viewBox="0 0 1200 340">
  <defs>{BG_DEFS}
    <linearGradient id="name" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#e0e7ff"/>
      <stop offset="45%" stop-color="#c4b5fd"/>
      <stop offset="100%" stop-color="#67e8f9"/>
    </linearGradient>
    <clipPath id="frame"><rect width="1200" height="340" rx="22"/></clipPath>
  </defs>
  <style>
    .tw {{ animation: tw 3s ease-in-out infinite; }}
    @keyframes tw {{ 0%,100% {{ opacity:.15 }} 50% {{ opacity:.9 }} }}
    .o1 {{ animation: f1 14s ease-in-out infinite; }}
    .o2 {{ animation: f2 18s ease-in-out infinite; }}
    .o3 {{ animation: f1 22s ease-in-out infinite reverse; }}
    @keyframes f1 {{ 0%,100% {{ transform: translate(0,0) }} 50% {{ transform: translate(90px,30px) }} }}
    @keyframes f2 {{ 0%,100% {{ transform: translate(0,0) }} 50% {{ transform: translate(-110px,-20px) }} }}
    .fade {{ animation: fade 1.4s ease-out both; }}
    .fade2 {{ animation: fade 1.4s .4s ease-out both; }}
    .fade3 {{ animation: fade 1.4s .8s ease-out both; }}
    @keyframes fade {{ from {{ transform: translateY(14px) }} to {{ transform: translateY(0) }} }}
    .cur {{ animation: blink 1s steps(1) infinite; }}
    @keyframes blink {{ 50% {{ opacity:0 }} }}
    .scan {{ animation: scan 6s linear infinite; }}
    @keyframes scan {{ from {{ transform: translateX(-400px) }} to {{ transform: translateX(1600px) }} }}
  </style>
  <g clip-path="url(#frame)">
    <rect width="1200" height="340" fill="url(#bg)"/>
    <rect width="1200" height="340" fill="url(#grid)"/>
    <circle class="o1" cx="210" cy="90" r="150" fill="#6366f1" opacity=".45" filter="url(#blur)"/>
    <circle class="o2" cx="1000" cy="250" r="170" fill="#06b6d4" opacity=".35" filter="url(#blur)"/>
    <circle class="o3" cx="640" cy="330" r="120" fill="#a855f7" opacity=".30" filter="url(#blur)"/>
    {''.join(stars)}
    <rect class="scan" x="0" y="0" width="260" height="2" fill="url(#accent)" opacity=".7"/>
    <g text-anchor="middle">
      <text class="fade" x="600" y="92" font-family="{MONO}" font-size="16" fill="#818cf8" letter-spacing="4">&lt; HELLO WORLD /&gt;</text>
      <text class="fade" x="600" y="160" font-family="{SANS}" font-size="58" font-weight="800" fill="url(#name)">Harshvardhan Singh Shekhawat</text>
      <text class="fade2" x="600" y="205" font-family="{SANS}" font-size="22" fill="#cbd5e1" letter-spacing="1">Full-Stack Developer  ·  Data Analyst  ·  Software Engineer</text>
    </g>
    <g class="fade3">
      <rect x="330" y="240" width="540" height="46" rx="12" fill="#0b1224" stroke="url(#accent)" stroke-opacity=".8"/>
      <circle cx="354" cy="263" r="5" fill="#f87171"/>
      <circle cx="372" cy="263" r="5" fill="#fbbf24"/>
      <circle cx="390" cy="263" r="5" fill="#34d399"/>
      <text x="414" y="269" font-family="{MONO}" font-size="16" fill="#e2e8f0"><tspan fill="#22d3ee">~$</tspan> building real-time apps &amp; data stories</text>
      <rect class="cur" x="840" y="254" width="9" height="19" fill="#22d3ee"/>
    </g>
  </g>
  <rect x="1" y="1" width="1198" height="338" rx="22" fill="none" stroke="url(#accent)" stroke-opacity=".35"/>
</svg>
"""
write("header.svg", header)


# ---------------------------------------------------------- section titles
def section(fname, title):
    w = len(title) * 17 + 150
    x0 = (1200 - w) / 2
    svg = f"""
<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="90" viewBox="0 0 1200 90">
  <defs>{BG_DEFS}
    <linearGradient id="lineL" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#6366f1" stop-opacity="0"/>
      <stop offset="100%" stop-color="#818cf8"/>
    </linearGradient>
    <linearGradient id="lineR" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#22d3ee"/>
      <stop offset="100%" stop-color="#22d3ee" stop-opacity="0"/>
    </linearGradient>
  </defs>
  <style>
    .p {{ animation: pulse 3s ease-in-out infinite; }}
    @keyframes pulse {{ 0%,100% {{ opacity:.55 }} 50% {{ opacity:1 }} }}
    .dot {{ animation: run 4s linear infinite; }}
    @keyframes run {{ from {{ transform: translateX(0) }} to {{ transform: translateX({x0 - 60:.0f}px) }} }}
    .dot2 {{ animation: run2 4s linear infinite; }}
    @keyframes run2 {{ from {{ transform: translateX(0) }} to {{ transform: translateX(-{x0 - 60:.0f}px) }} }}
  </style>
  <rect class="p" x="40" y="44" width="{x0 - 60:.0f}" height="2" fill="url(#lineL)"/>
  <rect class="p" x="{x0 + w + 20:.0f}" y="44" width="{x0 - 60:.0f}" height="2" fill="url(#lineR)"/>
  <circle class="dot" cx="40" cy="45" r="3" fill="#a5b4fc"/>
  <circle class="dot2" cx="1160" cy="45" r="3" fill="#67e8f9"/>
  <rect x="{x0:.0f}" y="15" width="{w:.0f}" height="60" rx="30" fill="url(#bg)" stroke="url(#accent)" stroke-width="1.5"/>
  <text x="600" y="54" text-anchor="middle" font-family="{SANS}" font-size="26" font-weight="700" fill="#f1f5f9">
    <tspan fill="#818cf8" font-family="{MONO}">&lt;</tspan> {escape(title)} <tspan fill="#22d3ee" font-family="{MONO}">/&gt;</tspan>
  </text>
</svg>
"""
    write(fname, svg)


section("title-tech.svg", "Tech Stack")
section("title-projects.svg", "Featured Projects")
section("title-connect.svg", "Let's Connect")


# ---------------------------------------------------------- project cards
def pill_row(techs, x, y, color):
    out, cx = [], x
    for t in techs:
        w = len(t) * 8 + 24
        out.append(
            f'<rect x="{cx}" y="{y}" width="{w}" height="28" rx="14" fill="{color}" fill-opacity=".14" stroke="{color}" stroke-opacity=".55"/>'
            f'<text x="{cx + w / 2}" y="{y + 19}" text-anchor="middle" font-family="{MONO}" font-size="13" fill="#e2e8f0">{escape(t)}</text>'
        )
        cx += w + 10
    return "".join(out)


def card(fname, title, tag, desc, techs, color, color2):
    lines = textwrap.wrap(desc, 52)
    desc_svg = "".join(
        f'<tspan x="32" dy="{0 if i == 0 else 24}">{escape(l)}</tspan>' for i, l in enumerate(lines)
    )
    svg = f"""
<svg xmlns="http://www.w3.org/2000/svg" width="540" height="250" viewBox="0 0 540 250">
  <defs>{BG_DEFS}
    <linearGradient id="edge" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0%" stop-color="{color}"/>
      <stop offset="100%" stop-color="{color2}"/>
    </linearGradient>
    <clipPath id="c"><rect width="540" height="250" rx="18"/></clipPath>
  </defs>
  <style>
    .g {{ animation: g 6s ease-in-out infinite; }}
    @keyframes g {{ 0%,100% {{ transform: translate(0,0) }} 50% {{ transform: translate(-40px,25px) }} }}
  </style>
  <g clip-path="url(#c)">
    <rect width="540" height="250" fill="url(#bg)"/>
    <rect width="540" height="250" fill="url(#grid)"/>
    <circle class="g" cx="500" cy="30" r="90" fill="{color}" opacity=".35" filter="url(#blur)"/>
    <rect width="540" height="4" fill="url(#edge)"/>
  </g>
  <rect x="1" y="1" width="538" height="248" rx="18" fill="none" stroke="url(#edge)" stroke-opacity=".6" stroke-width="1.5"/>
  <text x="32" y="44" font-family="{MONO}" font-size="13" fill="{color}" letter-spacing="2">{escape(tag)}</text>
  <text x="32" y="80" font-family="{SANS}" font-size="25" font-weight="700" fill="#f8fafc">{escape(title)}</text>
  <text x="500" y="80" text-anchor="end" font-family="{SANS}" font-size="24" fill="{color2}">↗</text>
  <text y="114" font-family="{SANS}" font-size="16" fill="#94a3b8">{desc_svg}</text>
  {pill_row(techs, 32, 196, color)}
</svg>
"""
    write(fname, svg)


card("card-kanban.svg", "Collaborative Kanban", "FULL-STACK · REAL-TIME",
     "Multi-user board synced live over WebSockets. Fractional indexing and Postgres row locks keep concurrent card moves conflict-free.",
     ["TypeScript", "React", "Fastify", "PostgreSQL"], "#818cf8", "#22d3ee")
card("card-expense.svg", "Expense Splitter", "FULL-STACK · ALGORITHMS",
     "Settles group expenses in the fewest possible payments with a greedy min-cash-flow algorithm. Money stored as integer paise: zero rounding errors.",
     ["React", "Node.js", "Express", "SQLite"], "#34d399", "#22d3ee")
card("card-oee.svg", "Production OEE Dashboard", "DATA · OPERATIONS",
     "Operations analytics for a bottling line covering production efficiency, downtime, quality and OEE across machines and shifts.",
     ["Python", "pandas", "Dashboards"], "#fbbf24", "#f97316")
card("card-d2c.svg", "D2C Skincare Analytics", "DATA · BUSINESS INTELLIGENCE",
     "Multi-page BI dashboard turning six relational tables into executive views on revenue, profitability, returns and customer segments.",
     ["Python", "Streamlit", "Plotly"], "#f472b6", "#a78bfa")
card("card-hotel.svg", "Hotel Booking Analysis", "DATA · ANALYTICS",
     "End-to-end analysis of cancellation behaviour, booking-channel risk, stay-length patterns and net revenue stability.",
     ["Python", "Streamlit", "pandas"], "#38bdf8", "#818cf8")
card("card-aircanvas.svg", "Air Canvas", "COMPUTER VISION",
     "Draw in the air! A virtual canvas that tracks a coloured pointer through your webcam in real time.",
     ["Python", "OpenCV"], "#a78bfa", "#f472b6")


# ---------------------------------------------------------------- footer
footer = f"""
<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="160" viewBox="0 0 1200 160">
  <defs>{BG_DEFS}</defs>
  <style>
    .w1 {{ animation: wv 9s ease-in-out infinite; }}
    .w2 {{ animation: wv 12s ease-in-out infinite reverse; }}
    @keyframes wv {{ 0%,100% {{ transform: translateX(0) }} 50% {{ transform: translateX(-120px) }} }}
  </style>
  <path class="w2" d="M0 70 Q150 30 300 70 T600 70 T900 70 T1200 70 T1500 70 V160 H0 Z" fill="#22d3ee" opacity=".25"/>
  <path class="w1" d="M0 90 Q150 50 300 90 T600 90 T900 90 T1200 90 T1500 90 V160 H0 Z" fill="#6366f1" opacity=".45"/>
  <path d="M0 110 Q150 80 300 110 T600 110 T900 110 T1200 110 V160 H0 Z" fill="url(#bg)"/>
  <text x="600" y="143" text-anchor="middle" font-family="{MONO}" font-size="15" fill="#a5b4fc" letter-spacing="2">thanks for stopping by  ✦  let's build something together</text>
</svg>
"""
write("footer.svg", footer)
print("ok", sorted(os.listdir(OUT)))
