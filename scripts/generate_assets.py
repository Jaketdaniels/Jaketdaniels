#!/usr/bin/env python3
"""Generate bespoke dark & light SVG assets for the Jaketdaniels GitHub profile."""

from pathlib import Path
import html

OUT = Path(__file__).resolve().parent.parent / "assets"
OUT.mkdir(parents=True, exist_ok=True)

THEMES = {
    "dark": {
        "bg": "#0B0F19",
        "card_bg": "#111827",
        "card_bg2": "#0F172A",
        "border": "#1F2937",
        "border_hi": "#334155",
        "grid": "#1E293B",
        "grid_op": "0.35",
        "text": "#F8FAFC",
        "muted": "#94A3B8",
        "dim": "#64748B",
        "pill_bg": "#172033",
        "pill_border": "#263449",
        "pill_text": "#CBD5E1",
        "amber": "#F59E0B",
        "coral": "#F43F5E",
        "cyan": "#22D3EE",
        "emerald": "#34D399",
        "violet": "#A78BFA",
        "magenta": "#E879F9",
        "blue": "#38BDF8",
    },
    "light": {
        "bg": "#F8FAFC",
        "card_bg": "#FFFFFF",
        "card_bg2": "#F1F5F9",
        "border": "#E2E8F0",
        "border_hi": "#CBD5E1",
        "grid": "#CBD5E1",
        "grid_op": "0.45",
        "text": "#0F172A",
        "muted": "#475569",
        "dim": "#64748B",
        "pill_bg": "#F1F5F9",
        "pill_border": "#CBD5E1",
        "pill_text": "#334155",
        "amber": "#D97706",
        "coral": "#E11D48",
        "cyan": "#0891B2",
        "emerald": "#059669",
        "violet": "#7C3AED",
        "magenta": "#C026D3",
        "blue": "#0284C7",
    },
}

FONT_SANS = "-apple-system, BlinkMacSystemFont, 'Segoe UI', Inter, Helvetica, Arial, sans-serif"
FONT_MONO = "ui-monospace, SFMono-Regular, 'SF Mono', Menlo, Consolas, monospace"


def esc(s: str) -> str:
    return html.escape(s, quote=True)


def make_hero(mode: str) -> str:
    t = THEMES[mode]
    glow_op = "0.22" if mode == "dark" else "0.14"
    pills = [
        ("RUST · V8", t["amber"]),
        ("ELIXIR · WASM", t["violet"]),
        ("CLOUDFLARE WORKERS", t["cyan"]),
        ("AGENT EVALS", t["emerald"]),
        ("COMMS & STRATEGY", t["coral"]),
    ]
    pill_svgs = []
    px = 40
    for label, dot_color in pills:
        w = len(label) * 6.8 + 28
        pill_svgs.append(
            f'<g transform="translate({px:.0f}, 212)">'
            f'<rect width="{w:.0f}" height="26" rx="13" fill="{t["pill_bg"]}" stroke="{t["pill_border"]}" stroke-width="1"/>'
            f'<circle cx="13" cy="13" r="3.2" fill="{dot_color}"/>'
            f'<text x="23" y="17" font-family="{FONT_MONO}" font-size="10.5" font-weight="600" letter-spacing="0.4" fill="{t["pill_text"]}">{esc(label)}</text>'
            f"</g>"
        )
        px += w + 10

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="880" height="268" viewBox="0 0 880 268" role="img" aria-label="Jake Daniels GitHub Profile Header">
  <defs>
    <pattern id="grid-{mode}" width="32" height="32" patternUnits="userSpaceOnUse">
      <path d="M 32 0 L 0 0 0 32" fill="none" stroke="{t["grid"]}" stroke-width="0.75" opacity="{t["grid_op"]}"/>
    </pattern>
    <radialGradient id="glow1-{mode}" cx="15%" cy="20%" r="55%">
      <stop offset="0%" stop-color="{t["amber"]}" stop-opacity="{glow_op}"/>
      <stop offset="100%" stop-color="{t["bg"]}" stop-opacity="0"/>
    </radialGradient>
    <radialGradient id="glow2-{mode}" cx="88%" cy="30%" r="50%">
      <stop offset="0%" stop-color="{t["cyan"]}" stop-opacity="{glow_op}"/>
      <stop offset="100%" stop-color="{t["bg"]}" stop-opacity="0"/>
    </radialGradient>
    <linearGradient id="accent-{mode}" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{t["amber"]}"/>
      <stop offset="50%" stop-color="{t["coral"]}"/>
      <stop offset="100%" stop-color="{t["cyan"]}"/>
    </linearGradient>
    <linearGradient id="prism-{mode}" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{t["amber"]}"/>
      <stop offset="55%" stop-color="{t["coral"]}"/>
      <stop offset="100%" stop-color="{t["cyan"]}"/>
    </linearGradient>
    <clipPath id="clip-hero-{mode}">
      <rect x="0.5" y="0.5" width="879" height="267" rx="16"/>
    </clipPath>
  </defs>
  <style>
    .pulse {{ animation: pulse 2.6s ease-in-out infinite; }}
    .blink {{ animation: blink 1.1s steps(2, start) infinite; }}
    .dash {{ stroke-dasharray: 260; stroke-dashoffset: 260; animation: draw 2.8s ease-out forwards; }}
    @keyframes pulse {{ 0%, 100% {{ opacity: 0.45; }} 50% {{ opacity: 1; }} }}
    @keyframes blink {{ 0%, 100% {{ opacity: 1; }} 50% {{ opacity: 0; }} }}
    @keyframes draw {{ to {{ stroke-dashoffset: 0; }} }}
  </style>

  <g clip-path="url(#clip-hero-{mode})">
    <rect width="880" height="268" fill="{t["bg"]}"/>
    <rect width="880" height="268" fill="url(#grid-{mode})"/>
    <rect width="880" height="268" fill="url(#glow1-{mode})"/>
    <rect width="880" height="268" fill="url(#glow2-{mode})"/>
    <rect x="0" y="0" width="880" height="3" fill="url(#accent-{mode})"/>

    <!-- Top telemetry strip -->
    <circle cx="48" cy="34" r="4" fill="{t["emerald"]}" class="pulse"/>
    <text x="60" y="38" font-family="{FONT_MONO}" font-size="11" font-weight="600" letter-spacing="1.2" fill="{t["muted"]}">FIELD DOSSIER // @JAKETDANIELS</text>
    <text x="840" y="38" text-anchor="end" font-family="{FONT_MONO}" font-size="11" letter-spacing="0.8" fill="{t["dim"]}">UK · NETM8.COM · OPEN TO GREAT WORK</text>
    <line x1="40" y1="54" x2="840" y2="54" stroke="{t["border"]}" stroke-width="1"/>

    <!-- Geometric Prism Emblem (Right) -->
    <g transform="translate(715, 76)">
      <polygon points="56,6 106,36 106,94 56,124 6,94 6,36" fill="{t["card_bg"]}" stroke="{t["border_hi"]}" stroke-width="1.2"/>
      <polygon points="56,16 96,40 56,64 16,40" fill="url(#prism-{mode})" opacity="0.22"/>
      <polygon points="56,16 96,40 56,112 16,40" fill="none" stroke="url(#prism-{mode})" stroke-width="1.6"/>
      <line x1="56" y1="16" x2="56" y2="112" stroke="{t["cyan"]}" stroke-width="1.2" opacity="0.8"/>
      <line x1="16" y1="40" x2="96" y2="40" stroke="{t["amber"]}" stroke-width="1" opacity="0.65"/>
      <circle cx="56" cy="40" r="3.5" fill="{t["text"]}"/>
    </g>

    <!-- Animated Signal Wave on right side (clear of text) -->
    <path class="dash" d="M 605 112 L 626 112 L 636 90 L 647 126 L 658 100 L 668 112 L 700 112" fill="none" stroke="url(#accent-{mode})" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" opacity="0.85"/>

    <!-- Main Identity -->
    <text x="40" y="108" font-family="{FONT_SANS}" font-size="38" font-weight="800" letter-spacing="-0.8" fill="{t["text"]}">Jake Daniels<tspan fill="{t["amber"]}">.</tspan></text>
    <rect x="282" y="84" width="10" height="24" rx="2" fill="{t["cyan"]}" class="blink"/>

    <text x="40" y="142" font-family="{FONT_SANS}" font-size="16" font-weight="500" fill="{t["text"]}">Systems builder, edge tinkerer &amp; 9-year communications strategist.</text>
    <text x="40" y="168" font-family="{FONT_SANS}" font-size="14" fill="{t["muted"]}">Shipping Rust/V8 runtimes, Elixir-on-WASM workers, coding-agent evals &amp; live products.</text>
    <text x="40" y="191" font-family="{FONT_MONO}" font-size="12" fill="{t["dim"]}">$ focus --current &quot;verifiable AI agents, edge runtimes, &amp; clear human narratives&quot;</text>

    <!-- Stack Pills -->
    {''.join(pill_svgs)}
  </g>

  <rect x="0.5" y="0.5" width="879" height="267" rx="16" fill="none" stroke="{t["border"]}" stroke-width="1"/>
</svg>
'''


PROJECTS = [
    {
        "slug": "elixir-workers",
        "title": "elixir-workers",
        "tag": "ELIXIR · C · WASM",
        "badge": "★ 4 · HEX ARCHIVE",
        "accent": "violet",
        "line1": "Write Elixir, deploy to Cloudflare Workers.",
        "line2": "Powered by AtomVM compiled to WebAssembly",
        "line3": "with Mix generator & local dev server.",
        "cmd": "mix archive.install hex elixir_workers",
    },
    {
        "slug": "bap",
        "title": "bap",
        "tag": "RUST · V8 RUNTIME",
        "badge": "CROSS-PLATFORM CLI",
        "accent": "amber",
        "line1": "Small V8-based JS & TS runtime written in Rust.",
        "line2": "Focused surface for files, TCP, HTTP, metrics,",
        "line3": "audited numerics & proof-specialized constants.",
        "cmd": "bap add <pkg> && bap run app.ts",
    },
    {
        "slug": "claimcheck",
        "title": "claimcheck",
        "tag": "TYPESCRIPT · AI EVALS",
        "badge": "RESEARCH HARNESS",
        "accent": "emerald",
        "line1": "How often do coding agents claim 'done' when",
        "line2": "a held-out check refutes it? Tests structured",
        "line3": "evidence requirements against unseen traps.",
        "cmd": "node run.mjs --tasks all --conditions all",
    },
    {
        "slug": "factory",
        "title": "factory · tariff.watch",
        "tag": "WORKERS · MCP · API",
        "badge": "LIVE · TARIFF.WATCH",
        "accent": "cyan",
        "line1": "Metered API factory on Cloudflare Workers.",
        "line2": "Flagship: source-first US tariff & trade layer",
        "line3": "with /llms.txt, Markdown snapshots & MCP.",
        "cmd": "curl https://tariff.watch/snapshot/latest.md",
    },
    {
        "slug": "dark-phoenix",
        "title": "elixir-fullstack-worker",
        "tag": "ELIXIR · D1 · DO",
        "badge": "★ 1 · DARK PHOENIX",
        "accent": "coral",
        "line1": "Realtime social map platform running Elixir",
        "line2": "on Cloudflare Workers (AtomVM WASM) with",
        "line3": "Durable Objects messaging & Better Auth.",
        "cmd": "HTTP -> JS Worker -> AtomVM WASM -> JSON",
    },
    {
        "slug": "neon-dash",
        "title": "neon-dash",
        "tag": "THREE.JS · WEBGL",
        "badge": "PLAYABLE IN BROWSER",
        "accent": "magenta",
        "line1": "Neon-soaked synthwave 3D endless runner.",
        "line2": "Procedural emissive textures, bloom shaders,",
        "line3": "glitch waves & mobile touch controls in 1 file.",
        "cmd": "jaketdaniels.github.io/neon-dash",
    },
]


def make_card(proj: dict, mode: str) -> str:
    t = THEMES[mode]
    accent = t[proj["accent"]]
    glow_op = "0.14" if mode == "dark" else "0.09"
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="430" height="174" viewBox="0 0 430 174" role="img" aria-label="{esc(proj['title'])}">
  <defs>
    <radialGradient id="cg-{proj['slug']}-{mode}" cx="95%" cy="10%" r="65%">
      <stop offset="0%" stop-color="{accent}" stop-opacity="{glow_op}"/>
      <stop offset="100%" stop-color="{t["card_bg"]}" stop-opacity="0"/>
    </radialGradient>
    <clipPath id="cc-{proj['slug']}-{mode}">
      <rect x="0.5" y="0.5" width="429" height="173" rx="14"/>
    </clipPath>
  </defs>

  <g clip-path="url(#cc-{proj['slug']}-{mode})">
    <rect width="430" height="174" fill="{t["card_bg"]}"/>
    <rect width="430" height="174" fill="url(#cg-{proj['slug']}-{mode})"/>
    <rect x="0" y="0" width="4" height="174" fill="{accent}"/>

    <!-- Top meta -->
    <circle cx="24" cy="24" r="4" fill="{accent}"/>
    <text x="35" y="28" font-family="{FONT_MONO}" font-size="10" font-weight="700" letter-spacing="0.8" fill="{accent}">{esc(proj['tag'])}</text>
    <text x="410" y="28" text-anchor="end" font-family="{FONT_MONO}" font-size="10" font-weight="600" letter-spacing="0.4" fill="{t["dim"]}">{esc(proj['badge'])}</text>

    <!-- Title -->
    <text x="20" y="57" font-family="{FONT_SANS}" font-size="20" font-weight="750" letter-spacing="-0.3" fill="{t["text"]}">{esc(proj['title'])}</text>

    <!-- Description -->
    <text x="20" y="81" font-family="{FONT_SANS}" font-size="12.8" fill="{t["muted"]}">{esc(proj['line1'])}</text>
    <text x="20" y="99" font-family="{FONT_SANS}" font-size="12.8" fill="{t["muted"]}">{esc(proj['line2'])}</text>
    <text x="20" y="117" font-family="{FONT_SANS}" font-size="12.8" fill="{t["muted"]}">{esc(proj['line3'])}</text>

    <!-- Command bar -->
    <rect x="20" y="134" width="390" height="26" rx="7" fill="{t["pill_bg"]}" stroke="{t["pill_border"]}" stroke-width="1"/>
    <text x="31" y="151" font-family="{FONT_MONO}" font-size="10.8" fill="{t["pill_text"]}"><tspan fill="{accent}">&gt; </tspan>{esc(proj['cmd'])}</text>
  </g>

  <rect x="0.5" y="0.5" width="429" height="173" rx="14" fill="none" stroke="{t["border"]}" stroke-width="1"/>
</svg>
'''


def make_timeline(mode: str) -> str:
    t = THEMES[mode]
    cols = [
        {
            "x": 36,
            "period": "2017 — 2020",
            "role": "Communications Manager",
            "org": "Coast to Capital (LEP)",
            "color": t["cyan"],
            "bullets": [
                "Led corporate comms strategy",
                "with senior leadership.",
                "Primary lead for press, key",
                "clients & public stakeholders.",
            ],
        },
        {
            "x": 312,
            "period": "2020 — 2023",
            "role": "BD & Marketing Manager",
            "org": "Coast to Capital (LEP)",
            "color": t["amber"],
            "bullets": [
                "COVID-19 grant comms: 450",
                "businesses reached in days.",
                "Corporate rebrand, £15k–£80k",
                "commissions & Board KPIs.",
            ],
        },
        {
            "x": 588,
            "period": "2023 — PRESENT",
            "role": "Founder & Consultant",
            "org": "Independent · netM8",
            "color": t["emerald"],
            "bullets": [
                "Built £60k+ digital & marketing",
                "consultancy from scratch.",
                "Shipped AI web apps, tvM8,",
                "edge runtimes & agent evals.",
            ],
        },
    ]

    col_svgs = []
    for c in cols:
        x = c["x"]
        by = 148
        b_lines = []
        for line in c["bullets"]:
            b_lines.append(
                f'<text x="{x + 14}" y="{by}" font-family="{FONT_SANS}" font-size="12.2" fill="{t["muted"]}">{esc(line)}</text>'
            )
            by += 18
        col_svgs.append(f'''
    <!-- Node -->
    <circle cx="{x + 14}" cy="66" r="6" fill="{t["bg"]}" stroke="{c['color']}" stroke-width="2.5"/>
    <circle cx="{x + 14}" cy="66" r="2.5" fill="{c['color']}"/>
    <!-- Card -->
    <rect x="{x}" y="84" width="256" height="146" rx="12" fill="{t["card_bg"]}" stroke="{t["border"]}" stroke-width="1"/>
    <text x="{x + 14}" y="105" font-family="{FONT_MONO}" font-size="10.2" font-weight="700" letter-spacing="0.8" fill="{c['color']}">{esc(c['period'])}</text>
    <text x="{x + 14}" y="125" font-family="{FONT_SANS}" font-size="15.5" font-weight="750" fill="{t["text"]}">{esc(c['role'])}</text>
    <text x="{x + 14}" y="140" font-family="{FONT_MONO}" font-size="10.5" fill="{t["dim"]}">{esc(c['org'])}</text>
    <line x1="{x + 14}" y1="148" x2="{x + 242}" y2="148" stroke="{t["border"]}" stroke-width="1" opacity="0.6"/>
    ''' + "\n".join(
            f'<text x="{x + 14}" y="{166 + i * 16}" font-family="{FONT_SANS}" font-size="11.8" fill="{t["muted"]}">{esc(line)}</text>'
            for i, line in enumerate(c["bullets"])
        ))

    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="880" height="252" viewBox="0 0 880 252" role="img" aria-label="Prior Work and Career Trajectory">
  <defs>
    <linearGradient id="track-{mode}" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{t["cyan"]}"/>
      <stop offset="50%" stop-color="{t["amber"]}"/>
      <stop offset="100%" stop-color="{t["emerald"]}"/>
    </linearGradient>
    <clipPath id="clip-tl-{mode}">
      <rect x="0.5" y="0.5" width="879" height="251" rx="16"/>
    </clipPath>
  </defs>

  <g clip-path="url(#clip-tl-{mode})">
    <rect width="880" height="252" fill="{t["bg"]}"/>
    <text x="36" y="34" font-family="{FONT_MONO}" font-size="11" font-weight="700" letter-spacing="1.2" fill="{t["muted"]}">PRIOR WORK &amp; TRAJECTORY // 9 YEARS ACROSS COMMS, COMMERCIAL &amp; ENGINEERING</text>
    <text x="844" y="34" text-anchor="end" font-family="{FONT_MONO}" font-size="10.5" fill="{t["dim"]}">BSc BUSINESS (2:1)</text>

    <!-- Connecting track -->
    <line x1="50" y1="66" x2="830" y2="66" stroke="url(#track-{mode})" stroke-width="2" opacity="0.75"/>

    {''.join(col_svgs)}
  </g>

  <rect x="0.5" y="0.5" width="879" height="251" rx="16" fill="none" stroke="{t["border"]}" stroke-width="1"/>
</svg>
'''


def make_footer(mode: str) -> str:
    t = THEMES[mode]
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="880" height="64" viewBox="0 0 880 64" role="img" aria-label="Footer">
  <defs>
    <linearGradient id="fbar-{mode}" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{t["amber"]}"/>
      <stop offset="50%" stop-color="{t["coral"]}"/>
      <stop offset="100%" stop-color="{t["cyan"]}"/>
    </linearGradient>
  </defs>
  <style>
    .fpulse {{ animation: fp 2.4s ease-in-out infinite; }}
    @keyframes fp {{ 0%, 100% {{ opacity: 0.4; }} 50% {{ opacity: 1; }} }}
  </style>
  <rect x="0.5" y="0.5" width="879" height="63" rx="12" fill="{t["card_bg"]}" stroke="{t["border"]}" stroke-width="1"/>
  <rect x="0.5" y="61" width="879" height="2.5" rx="1" fill="url(#fbar-{mode})"/>
  <circle cx="28" cy="32" r="4" fill="{t["emerald"]}" class="fpulse"/>
  <text x="42" y="36" font-family="{FONT_MONO}" font-size="11.5" font-weight="600" letter-spacing="0.6" fill="{t["text"]}">BUILDING AT THE INTERSECTION OF SYSTEMS ENGINEERING &amp; CLEAR COMMUNICATION</text>
  <text x="854" y="36" text-anchor="end" font-family="{FONT_MONO}" font-size="11" fill="{t["muted"]}">netm8.com</text>
</svg>
'''


def main() -> None:
    for mode in ("dark", "light"):
        (OUT / f"hero-{mode}.svg").write_text(make_hero(mode), encoding="utf-8")
        (OUT / f"timeline-{mode}.svg").write_text(make_timeline(mode), encoding="utf-8")
        (OUT / f"footer-{mode}.svg").write_text(make_footer(mode), encoding="utf-8")
        for p in PROJECTS:
            (OUT / f"card-{p['slug']}-{mode}.svg").write_text(make_card(p, mode), encoding="utf-8")
    print(f"Generated {len(list(OUT.glob('*.svg')))} SVG assets in {OUT}")


if __name__ == "__main__":
    main()
