"""Generate all retro pixel-art SVGs for Vishnu Vashishth's GitHub profile."""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from retro_kit import P, Text, frame, scanlines, sprite_paths, svg

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PIXEL_DIR = os.path.join(ROOT, "art", "pixel")
ARCADE_DIR = os.path.join(ROOT, "art", "arcade")

# ---------------------------------------------------------------------------
# Pixel Sprites
# ---------------------------------------------------------------------------

HERO_DEV = [
    "...RRRRRR...",
    "..RRRRRRRR..",
    "..SSSSSSSS..",
    "..SKSSSSKS..",
    "..SSSSSSSS..",
    "...BBBBBB...",
    "..BBBBBBBB..",
    ".GBBBBBBBBG.",
    ".GG.BBBB.GG.",
    "....BBBB....",
    "...NN..NN...",
    "...NN..NN...",
    "..KK....KK..",
]
HERO_KEY = {
    "R": P["amber"],
    "S": P["peach"],
    "K": P["black"],
    "B": P["green"],
    "G": P["jade"],
    "N": P["navy"],
    "K": P["black"],
}

BUG_SPRITE = [
    "..R....R..",
    "...RRRR...",
    "..RRRRRR..",
    ".RRWRRWRR.",
    ".RRRRRRRR.",
    "RRRRRRRRRR",
    "R.RRRRRR.R",
    "..R....R..",
]
BUG_KEY = {"R": P["red"], "W": P["white"]}

COFFEE_SPRITE = [
    "..W...W...",
    "...W...W..",
    ".WWWWWWW..",
    ".WBBBBBW..",
    ".WWWWWWWW.",
    ".WWWWWWW.W",
    ".WWWWWWW.W",
    ".WWWWWWWW.",
    "..WWWWW...",
]
COFFEE_KEY = {"W": P["white"], "B": P["brown"]}

CAT_SPRITE = [
    ".O....O.",
    ".OO..OO.",
    ".OOOOOO.",
    ".OYOOYO.",
    ".OOOOOO.",
    "..OOOO..",
    ".OOOOOO.",
    "OOOOOOOO",
    "OO....OO",
]
CAT_KEY = {"O": P["orange"], "Y": P["amber"]}


def wrap_lines(text, max_chars):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        cand = f"{cur} {w}".strip() if cur else w
        if len(cand) <= max_chars:
            cur = cand
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def write_svg(rel_path, content):
    path = os.path.join(ROOT, rel_path)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(content)


# ---------------------------------------------------------------------------
# Buttons & Navigation Pills
# ---------------------------------------------------------------------------

def make_pill(label, fill, edge, text_col=P["white"], w=None):
    T = Text()
    tw = T.width(label, 2)
    width = w or int(tw + 28)
    h = 30
    body = frame(0, 0, width - 2, h - 2, fill, edge, shadow=P["black"], step=2)
    body += T(label, (width - 2) / 2, 8, text_col, scale=2, anchor="middle")
    return svg(width, h, body, defs=T.defs(), title=label)


def generate_buttons():
    pills = {
        "btn-email.svg": ("EMAIL ME", P["panel2"], P["green"], P["green"]),
        "btn-play.svg": ("▶ PLAY GAME", "#1A3B22", P["amber"], P["amber"]),
        "btn-3d.svg": ("◆ OPEN IN 3D", "#122536", P["blue"], P["white"]),
        "btn-top.svg": ("↑ TOP", P["panel"], P["edge"], P["text"]),
        "nav-about.svg": ("ABOUT", P["panel"], P["edge"], P["text"]),
        "nav-systems.svg": ("SYSTEMS", P["panel"], P["edge"], P["text"]),
        "nav-arcade.svg": ("ARCADE", P["panel"], P["amber"], P["amber"]),
        "nav-stack.svg": ("STACK", P["panel"], P["edge"], P["text"]),
        "nav-activity.svg": ("3D SKYLINE", P["panel"], P["blue"], P["blue"]),
        "nav-contact.svg": ("CONTACT", P["panel"], P["edge"], P["text"]),
    }
    for name, (lbl, fill, edge, tc) in pills.items():
        write_svg(f"art/pixel/{name}", make_pill(lbl, fill, edge, tc))


# ---------------------------------------------------------------------------
# Section Headers
# ---------------------------------------------------------------------------

def make_title(tag, title, accent, narrow=False):
    W = 440 if narrow else 860
    H = 54
    T = Text()
    body = frame(2, 2, W - 8, H - 8, P["panel"], P["edge"], shadow=P["black"])
    badge = f"[{tag}]"
    body += T(badge, 20, 18, accent, scale=2)
    bx = 20 + T.width(badge, 2) + 14
    body += T(title, bx, 18, P["white"], scale=2)
    # Right decorative LEDs
    for i, col in enumerate([P["dim"], P["edge"], accent]):
        body += f'<rect x="{W - 54 + i * 12}" y="20" width="8" height="8" fill="{col}"/>'
    return svg(W, H, body, defs=T.defs(), title=title)


def generate_titles():
    titles = [
        ("title-about", "01", "PLAYER PROFILE", P["green"]),
        ("title-systems", "02", "SHIPPED SYSTEMS", P["amber"]),
        ("title-arcade", "03", "ARCADE :: 3AM HOLD THE LEDGER", P["amber"]),
        ("title-stack", "04", "TECH INVENTORY", P["green"]),
        ("title-activity", "05", "3D CONTRIBUTION SKYLINE", P["blue"]),
        ("title-contact", "06", "HIGH SCORES & CONTACT", P["green"]),
    ]
    for slug, tag, label, accent in titles:
        write_svg(f"art/pixel/{slug}.svg", make_title(tag, label, accent, False))
        narrow_label = label.replace("ARCADE :: ", "")
        write_svg(f"art/pixel/{slug}-narrow.svg", make_title(tag, narrow_label, accent, True))


# ---------------------------------------------------------------------------
# Hero Title Screen
# ---------------------------------------------------------------------------

def make_hero(narrow=False):
    W = 440 if narrow else 860
    H = 356 if narrow else 340
    T = Text()

    css = (
        ".blink{animation:bl 1.1s steps(2,start) infinite}"
        ".led{animation:ld 2.4s ease-in-out infinite}"
        ".bob{animation:bb 2.8s ease-in-out infinite}"
        "@keyframes bl{0%,49%{opacity:1}50%,100%{opacity:.22}}"
        "@keyframes ld{0%,100%{opacity:1}50%{opacity:.38}}"
        "@keyframes bb{0%,100%{transform:translateY(0)}50%{transform:translateY(-4px)}}"
        "@media(prefers-reduced-motion:reduce){*{animation:none!important}}"
    )

    defs = scanlines(W, H)
    body = frame(2, 2, W - 8, H - 8, P["bg"], P["edge_hi"], shadow=P["black"])
    body += f'<rect x="8" y="8" width="{W - 20}" height="{H - 20}" fill="url(#sc)"/>'

    # Starfield
    stars = [(44, 58), (112, 46), (188, 66), (274, 48), (348, 62), (402, 50),
             (496, 54), (582, 46), (664, 64), (748, 48), (812, 60)]
    for i, (sx, sy) in enumerate(stars):
        if sx < W - 26:
            col = P["amber"] if i % 4 == 0 else P["muted"]
            body += f'<rect x="{sx}" y="{sy}" width="2" height="2" fill="{col}" class="led"/>'

    # Top Arcade HUD
    body += T("1UP  03:00 UTC", 24, 20, P["green"], scale=2)
    if not narrow:
        body += T("HI-SCORE  1,918+", W / 2, 20, P["amber"], scale=2, anchor="middle")
        body += T("STAGE 04-PROD", W - 28, 20, P["text"], scale=2, anchor="end")
    else:
        body += T("HI 1,918+", W - 24, 20, P["amber"], scale=2, anchor="end")

    # Main Title
    title_scale = 3 if narrow else 5
    ty = 72 if narrow else 68
    body += T("HOLD THE LEDGER", W / 2 + 3, ty + 3, P["dim"], scale=title_scale, anchor="middle")
    body += T("HOLD THE LEDGER", W / 2, ty, P["green"], scale=title_scale, anchor="middle")

    sub_y = ty + (36 if narrow else 52)
    body += T("VISHNU VASHISHTH", W / 2, sub_y, P["white"], scale=2, anchor="middle")
    role = "BACKEND · PAYMENTS · DISTRIBUTED" if narrow else "BACKEND ENGINEER · PAYMENTS · DISTRIBUTED SYSTEMS"
    body += T(role, W / 2, sub_y + 22, P["amber"], scale=2, anchor="middle")

    # Stats chip bar
    chips = "3 MICROSERVICES · 14 LIBS" if narrow else "3 MICROSERVICES · 14 SHARED LIBS · ZERO DOUBLE SETTLEMENTS"
    body += frame(24, sub_y + 46, W - 52, 30, P["panel2"], P["edge"])
    body += T(chips, W / 2, sub_y + 54, P["text"], scale=2, anchor="middle")

    # Skyline + Pixel Characters at Bottom
    sky_y = H - 78
    bar_w = 18
    heights = [22, 34, 18, 44, 28, 38, 24, 46, 30, 20, 36, 42, 26, 32, 48, 24, 34, 28, 40, 22, 36]
    x = 18
    idx = 0
    while x + bar_w < W - 18:
        bh = heights[idx % len(heights)]
        by = sky_y + (48 - bh)
        body += f'<rect x="{x}" y="{by}" width="{bar_w - 2}" height="{bh}" fill="#0A1A10" stroke="#13301F" stroke-width="1"/>'
        if bh >= 30:
            body += f'<rect x="{x + 4}" y="{by + 6}" width="3" height="3" fill="{P["green"]}" class="led"/>'
            body += f'<rect x="{x + 10}" y="{by + 12}" width="3" height="3" fill="{P["amber"]}"/>'
        x += bar_w
        idx += 1

    # Ground line
    body += f'<rect x="10" y="{H - 30}" width="{W - 24}" height="4" fill="{P["edge"]}"/>'

    # Sprites standing on ground
    dev_x = 46 if narrow else 130
    bug_x = W - 92 if narrow else W - 170
    body += f'<g class="bob" transform="translate({dev_x} {H - 69}) scale(3)">{sprite_paths(HERO_DEV, HERO_KEY)}</g>'
    body += f'<g transform="translate({bug_x} {H - 54}) scale(3)">{sprite_paths(BUG_SPRITE, BUG_KEY)}</g>'

    # Blinking CTA
    cta = "▶ CLICK TO PLAY 3AM GAME"
    body += T(cta, W / 2, H - 54, P["amber"], scale=2, anchor="middle", cls="blink")

    defs += T.defs()
    return svg(
        W, H, body, css=css, defs=defs,
        title="Vishnu Vashishth — 3AM: Hold The Ledger",
        desc="Retro pixel title screen for Vishnu Vashishth: backend engineer working on payment infrastructure, microservices, gRPC, LLM infra, and data recovery.",
    )


# ---------------------------------------------------------------------------
# About Card
# ---------------------------------------------------------------------------

def make_about(narrow=False):
    W = 440 if narrow else 860
    T = Text()

    # Custom 3AM Studio Pixel Scene (180x132 scaled 1x)
    def studio_scene(ox, oy):
        s = f'<g transform="translate({ox} {oy})">'
        s += frame(0, 0, 210, 152, "#070E09", P["edge"])
        # Window showing 03:00 moon & stars
        s += '<rect x="14" y="14" width="64" height="44" fill="#0B1628" stroke="#1F7A45" stroke-width="2"/>'
        s += '<rect x="56" y="20" width="12" height="12" fill="#FACC15"/>'
        s += '<rect x="24" y="24" width="3" height="3" fill="#FFF1E8"/>'
        s += '<rect x="38" y="34" width="3" height="3" fill="#4ADE80"/>'
        # Server tower on right with blinking LEDs + sleeping cat
        s += '<rect x="148" y="42" width="46" height="86" fill="#0E1E14" stroke="#1F7A45" stroke-width="2"/>'
        for ry in (52, 66, 80, 94, 108):
            s += f'<rect x="155" y="{ry}" width="32" height="6" fill="#060A07"/>'
            s += f'<rect x="157" y="{ry + 2}" width="4" height="2" fill="{P["green"]}"/>'
            s += f'<rect x="164" y="{ry + 2}" width="4" height="2" fill="{P["amber"]}"/>'
        s += f'<g transform="translate(157 18) scale(3)">{sprite_paths(CAT_SPRITE, CAT_KEY)}</g>'
        # Desk + Dual Monitors
        s += '<rect x="16" y="114" width="124" height="10" fill="#5F3B26"/>'
        s += '<rect x="26" y="72" width="48" height="36" fill="#060A07" stroke="#4ADE80" stroke-width="2"/>'
        s += '<rect x="82" y="76" width="42" height="32" fill="#060A07" stroke="#29ADFF" stroke-width="2"/>'
        s += '<rect x="32" y="80" width="28" height="3" fill="#4ADE80"/>'
        s += '<rect x="32" y="87" width="36" height="3" fill="#FACC15"/>'
        s += '<rect x="32" y="94" width="22" height="3" fill="#5E9C78"/>'
        s += '<rect x="88" y="84" width="24" height="3" fill="#29ADFF"/>'
        s += '<rect x="88" y="91" width="30" height="3" fill="#4ADE80"/>'
        # Coffee mug
        s += f'<g transform="translate(126 98) scale(1.6)">{sprite_paths(COFFEE_SPRITE, COFFEE_KEY)}</g>'
        s += '</g>'
        return s

    facts = [
        ("ROLE", "Backend & Distributed Systems", P["green"]),
        ("SCOPE", "Payments · AI Chat Infra · Recovery", P["amber"]),
        ("STACK", "3 Microservices · 14 Shared Libs", P["blue"]),
        ("ETHOS", "Failure cases > happy path", P["text"]),
    ]

    if narrow:
        bio_lines = wrap_lines(
            "I spend most of my time in the unglamorous half of the stack — the part that has to be correct at 3am.",
            32,
        )
        H = 210 + len(bio_lines) * 20 + len(facts) * 32 + 34
        body = frame(2, 2, W - 8, H - 8, P["panel"], P["edge"], shadow=P["black"])
        body += studio_scene((W - 210) // 2, 18)
        y = 186
        for line in bio_lines:
            body += T(line, 24, y, P["white"], scale=2)
            y += 20
        y += 12
        for k, v, col in facts:
            body += T(f"{k}:", 24, y, col, scale=2)
            body += T(v, 24, y + 15, P["text"], scale=1.5 if len(v) > 28 else 2)
            y += 36
    else:
        bio_lines = wrap_lines(
            "I spend most of my time in the unglamorous half of the stack — the part that has to be correct at 3am. Mostly payment infrastructure and AI chat plumbing.",
            46,
        )
        H = 216
        body = frame(2, 2, W - 8, H - 8, P["panel"], P["edge"], shadow=P["black"])
        body += studio_scene(24, 28)
        tx = 258
        y = 28
        for line in bio_lines:
            body += T(line, tx, y, P["white"], scale=2)
            y += 22
        y += 12
        for k, v, col in facts:
            body += T(f"{k:<6}", tx, y, col, scale=2)
            body += T(v, tx + 96, y, P["text"], scale=2)
            y += 24

    return svg(W, H, body, defs=T.defs(), title="About Vishnu Vashishth")


# ---------------------------------------------------------------------------
# Systems / Experience Cards
# ---------------------------------------------------------------------------

SYSTEMS = [
    (
        "01",
        "PAYMENT PLATFORM",
        P["amber"],
        "One provider-agnostic service owns checkout across products. Registry + per-app config, API GW -> Lambda -> SQS webhook intake, idempotent settlement, stale-write guards, and gRPC contracts.",
    ),
    (
        "02",
        "TELEMETRY & LOGGING",
        P["green"],
        "Correlation IDs minted on every request, per-handler gRPC request scope, and linear-time bounded JSON field shedding so capped logs stay parseable and failed calls keep context.",
    ),
    (
        "03",
        "LLM INFRASTRUCTURE",
        P["blue"],
        "Multi-provider routing handling edge quirks like OpenAI vs Groq stop-sequence limits, bounded chat history per turn, shared prompt management, and resolved sampling telemetry.",
    ),
    (
        "04",
        "ASYNC MEDIA PIPELINE",
        P["green"],
        "Moved character image generation off the request path onto BullMQ and split the image-gen worker out of the monolith into its own deployable service alongside text generation.",
    ),
    (
        "05",
        "DATA RECOVERY",
        P["red"],
        "Rebuilt a RocksDB missing CURRENT and MANIFEST, repaired a gap in a Delta change data feed, and reconstructed what reads of a PostgreSQL table returned during an incident.",
    ),
    (
        "06",
        "ADMIN PLATFORM",
        P["amber"],
        "Built an admin API and control panel for workflows, routes, and generation engines behind required admin authentication.",
    ),
]


def make_systems(narrow=False):
    W = 440 if narrow else 860
    T = Text()
    max_chars = 31 if narrow else 62

    cards = []
    cur_y = 18
    for num, title, col, desc in SYSTEMS:
        lines = wrap_lines(desc, max_chars)
        ch = 44 + len(lines) * 20 + 14
        cards.append((cur_y, ch, num, title, col, lines))
        cur_y += ch + 14

    H = cur_y + 10
    body = frame(2, 2, W - 8, H - 8, P["bg"], P["edge"], shadow=P["black"])
    for cy, ch, num, title, col, lines in cards:
        body += frame(16, cy, W - 36, ch, P["panel"], P["dim"])
        body += f'<rect x="18" y="{cy + 2}" width="6" height="{ch - 4}" fill="{col}"/>'
        body += T(f"[{num}] {title}", 34, cy + 14, col, scale=2)
        ly = cy + 40
        for line in lines:
            body += T(line, 34, ly, P["text"], scale=2)
            ly += 20

    return svg(W, H, body, defs=T.defs(), title="What Vishnu Works On")


# ---------------------------------------------------------------------------
# Arcade Intro + Animated Demo SVG
# ---------------------------------------------------------------------------

def make_arcade_card(narrow=False):
    W = 440 if narrow else 860
    T = Text()
    max_chars = 32 if narrow else 64
    lines = wrap_lines(
        "3AM: HOLD THE LEDGER — a multi-level 8-bit platformer I built from scratch in HTML5 Canvas + Web Audio. Dodge duplicate Stripe webhooks, recover RocksDB manifests, survive Groq stop-sequence lasers, and beat the 3AM Chaos Monkey boss.",
        max_chars,
    )
    H = 66 + len(lines) * 20 + 24
    body = frame(2, 2, W - 8, H - 8, P["panel"], P["amber"], shadow=P["black"])
    body += T("STAGE 1-4 :: WEBHOOK STORM -> ROCKSDB -> LLM EDGE -> BOSS", 22, 18, P["amber"], scale=2 if not narrow else 1.5)
    y = 46
    for line in lines:
        body += T(line, 22, y, P["white"], scale=2)
        y += 20
    body += T("CONTROLS: ARROWS / WASD + SPACE · MOBILE TOUCH PAD INCLUDED", 22, y + 6, P["green"], scale=1.5 if narrow else 2)
    return svg(W, H, body, defs=T.defs(), title="3AM: Hold The Ledger Arcade")


def make_arcade_demo():
    W, H = 680, 220
    T = Text()
    css = (
        ".hero{animation:runHero 6s linear infinite}"
        ".bug{animation:patrol 6s linear infinite}"
        ".coin1{animation:coinPop 6s steps(1) infinite}"
        ".coffee{animation:coffeePop 6s steps(1) infinite}"
        ".blink{animation:bl 1s steps(2,start) infinite}"
        "@keyframes runHero{"
        "0%{transform:translate(36px,139px)}"
        "22%{transform:translate(168px,139px)}"
        "32%{transform:translate(212px,94px)}"
        "44%{transform:translate(274px,139px)}"
        "62%{transform:translate(382px,102px)}"
        "74%{transform:translate(442px,139px)}"
        "92%{transform:translate(566px,139px)}"
        "100%{transform:translate(36px,139px)}"
        "}"
        "@keyframes patrol{"
        "0%{transform:translate(470px,154px);opacity:1}"
        "58%{transform:translate(382px,154px);opacity:1}"
        "64%{transform:translate(382px,162px) scaleY(.4);opacity:1}"
        "72%{transform:translate(382px,162px) scaleY(.4);opacity:0}"
        "99%{opacity:0}"
        "100%{transform:translate(470px,154px);opacity:1}"
        "}"
        "@keyframes coinPop{"
        "0%,50%{opacity:1}52%,100%{opacity:0}"
        "}"
        "@keyframes coffeePop{"
        "0%,30%{opacity:0}32%,55%{opacity:1}58%,100%{opacity:0}"
        "}"
        "@keyframes bl{0%,49%{opacity:1}50%,100%{opacity:.2}}"
        "@media(prefers-reduced-motion:reduce){*{animation:none!important}}"
    )
    defs = scanlines(W, H)
    body = frame(2, 2, W - 8, H - 8, "#070F0A", P["edge_hi"], shadow=P["black"])
    body += f'<rect x="8" y="8" width="{W - 20}" height="{H - 20}" fill="url(#sc)"/>'

    # HUD
    body += T("3AM: HOLD THE LEDGER", 20, 16, P["green"], scale=2)
    body += T("SETTLED: 100%", 360, 16, P["amber"], scale=2)
    body += T("LIVES ♥♥♥", W - 24, 16, P["red"], scale=2, anchor="end")

    # Floating [?] Coffee Block + SQS Coin
    body += frame(206, 74, 30, 30, P["amber"], P["brown"])
    body += T("?", 215, 81, P["black"], scale=2)
    body += f'<g class="coffee" transform="translate(210 46) scale(2)">{sprite_paths(COFFEE_SPRITE, COFFEE_KEY)}</g>'

    # Floating Ledger Coins
    for cx in (320, 480):
        body += f'<g class="coin1"><rect x="{cx}" y="96" width="16" height="16" fill="{P["amber"]}" stroke="{P["orange"]}" stroke-width="2"/><text/></g>'
    body += T("$", 324, 98, P["black"], scale=2, cls="coin1")
    body += T("$", 484, 98, P["black"], scale=2, cls="coin1")

    # PROD Server Gate on Right
    body += frame(566, 98, 72, 82, "#0E2316", P["green"])
    body += T("PROD", 602, 110, P["green"], scale=2, anchor="middle")
    body += f'<rect x="582" y="132" width="40" height="8" fill="{P["amber"]}" class="blink"/>'
    body += f'<rect x="582" y="148" width="40" height="8" fill="{P["green"]}"/>'
    body += f'<rect x="582" y="164" width="40" height="8" fill="{P["blue"]}"/>'

    # Ground Blocks
    for gx in range(10, W - 26, 28):
        body += f'<rect x="{gx}" y="178" width="26" height="28" fill="#112A1A" stroke="#1F7A45" stroke-width="2"/>'

    # Animated Sprites
    body += f'<g class="hero"><g transform="scale(3)">{sprite_paths(HERO_DEV, HERO_KEY)}</g></g>'
    body += f'<g class="bug"><g transform="scale(3)">{sprite_paths(BUG_SPRITE, BUG_KEY)}</g></g>'

    body += T("CLICK TO PLAY FULL GAME", W / 2, 42, P["text"], scale=2, anchor="middle", cls="blink")
    defs += T.defs()
    return svg(W, H, body, css=css, defs=defs, title="3AM: Hold The Ledger Gameplay Preview")


# ---------------------------------------------------------------------------
# Stack Card
# ---------------------------------------------------------------------------

STACK_ROWS = [
    ("LANGUAGES", "TypeScript · JavaScript · Python", P["amber"]),
    ("BACKEND", "NestJS · Node.js · gRPC · Protobuf · BullMQ", P["green"]),
    ("DATA", "MongoDB · Mongoose · Redis · Typesense", P["blue"]),
    ("CLOUD", "AWS (SQS, S3, KMS, Secrets, Firehose, Lambda, API GW) · Docker", P["green"]),
    ("PAYMENTS", "Stripe · PayPal", P["amber"]),
    ("TOOLING", "GitHub Actions · Jest · Axiom · GrowthBook", P["text"]),
]


def make_stack(narrow=False):
    W = 440 if narrow else 860
    T = Text()
    y = 22
    rows_svg = ""
    for k, v, col in STACK_ROWS:
        if narrow:
            lines = wrap_lines(v, 31)
            rows_svg += T(f"[{k}]", 22, y, col, scale=2)
            y += 20
            for ln in lines:
                rows_svg += T(ln, 22, y, P["text"], scale=2)
                y += 18
            y += 10
        else:
            lines = wrap_lines(v, 50)
            rows_svg += T(f"{k:<10}", 26, y, col, scale=2)
            for idx, ln in enumerate(lines):
                rows_svg += T(ln, 184, y + idx * 20, P["text"], scale=2)
            y += max(28, len(lines) * 20 + 10)

    H = y + 12
    body = frame(2, 2, W - 8, H - 8, P["panel"], P["edge"], shadow=P["black"]) + rows_svg
    return svg(W, H, body, defs=T.defs(), title="Tech Stack Inventory")


# ---------------------------------------------------------------------------
# Contact / High Scores Card
# ---------------------------------------------------------------------------

SCORES = [
    ("1ST", "0 DOUBLE SETTLEMENTS", "IDEMPOTENT", P["amber"]),
    ("2ND", "1,918+ CONTRIBUTIONS", "PAST YEAR", P["green"]),
    ("3RD", "3 SERVICES · 14 LIBS", "IN PROD", P["blue"]),
    ("4TH", "ROCKSDB + WAL RECOVERY", "ZERO LOSS", P["green"]),
    ("5TH", "YOUR TEAM NEXT?", "OPEN TO TALK", P["white"]),
]


def make_contact(narrow=False):
    W = 440 if narrow else 860
    T = Text()
    H = 266 if narrow else 236
    body = frame(2, 2, W - 8, H - 8, P["panel"], P["edge_hi"], shadow=P["black"])
    body += T("★ HIGH SCORES ★", W / 2, 18, P["amber"], scale=2, anchor="middle")

    y = 50
    for rank, feat, tag, col in SCORES:
        if narrow:
            body += T(rank, 22, y, col, scale=2)
            body += T(feat, 72, y, P["text"], scale=2)
            y += 24
        else:
            body += T(rank, 44, y, col, scale=2)
            body += T(feat, 118, y, P["text"], scale=2)
            body += T(tag, W - 44, y, col, scale=2, anchor="end")
            y += 24

    body += f'<line x1="22" y1="{y + 6}" x2="{W - 26}" y2="{y + 6}" stroke="{P["dim"]}" stroke-width="2"/>'
    email = "vishnuvashisth31273@gmail.com"
    if narrow:
        body += T("PING FOR BACKEND / PAYMENTS:", W / 2, y + 18, P["muted"], scale=1.5, anchor="middle")
        body += T(email, W / 2, y + 36, P["green"], scale=1.5, anchor="middle")
    else:
        body += T("BACKEND ARCHITECTURE · PAYMENTS · RELIABILITY", W / 2, y + 18, P["muted"], scale=2, anchor="middle")
        body += T(email, W / 2, y + 40, P["green"], scale=2, anchor="middle")

    return svg(W, H, body, defs=T.defs(), title="High Scores and Contact")


def main():
    generate_buttons()
    generate_titles()
    for narrow in (False, True):
        suf = "-narrow" if narrow else ""
        write_svg(f"art/pixel/hero{suf}.svg", make_hero(narrow))
        write_svg(f"art/pixel/about{suf}.svg", make_about(narrow))
        write_svg(f"art/pixel/systems{suf}.svg", make_systems(narrow))
        write_svg(f"art/pixel/arcade{suf}.svg", make_arcade_card(narrow))
        write_svg(f"art/pixel/stack{suf}.svg", make_stack(narrow))
        write_svg(f"art/pixel/contact{suf}.svg", make_contact(narrow))
    write_svg("art/arcade/demo.svg", make_arcade_demo())
    print("Generated pixel SVGs and arcade demo.")


if __name__ == "__main__":
    main()
