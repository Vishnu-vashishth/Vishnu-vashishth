"""Modern vector 3D Contribution Skyline generator for Vishnu Vashishth.

Uses crisp high-DPI monospace/sans SVG typography (never tiny bitmap text),
keeps every pin full-height at t=0 for static/reduced-motion safety, and writes
docs/skyline/data.json + art/skyline/*.svg + README.md range cards.
"""

import datetime
import json
import math
import os
import re
import sys
import time
import urllib.error
import urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW = "https://raw.githubusercontent.com/Vishnu-vashishth/Vishnu-vashishth/main"
PAGE = "https://vishnu-vashishth.github.io/Vishnu-vashishth/skyline/"
DATA_PATH = os.environ.get("SKYLINE_DATA", os.path.join(ROOT, "docs", "skyline", "data.json"))

BG = "#060A07"
BORDER = "#13301F"
EDGE = "#1F7A45"
GRN = "#4ADE80"
AMB = "#FACC15"
DIM = "#5E9C78"
TXT = "#CFEBD9"
MONO = "ui-monospace,'SF Mono','JetBrains Mono',Menlo,Consolas,monospace"
LEVELS = ["#13301F", "#1F7A45", "#2EA043", "#4ADE80", "#FACC15"]
MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]


def _get(url, accept="text/html", tries=4):
    headers = {"User-Agent": "vishnu-skyline", "Accept": accept}
    if url.startswith("https://api.github.com/") and os.environ.get("GITHUB_TOKEN"):
        headers["Authorization"] = "Bearer " + os.environ["GITHUB_TOKEN"]
    for attempt in range(tries):
        try:
            req = urllib.request.Request(url, headers=headers)
            with urllib.request.urlopen(req, timeout=30) as resp:
                return resp.read().decode("utf-8", "replace")
        except urllib.error.HTTPError as exc:
            if (exc.code < 500 and exc.code != 429) or attempt == tries - 1:
                raise
            reason = f"HTTP {exc.code}"
        except (urllib.error.URLError, TimeoutError, ConnectionError) as exc:
            if attempt == tries - 1:
                raise
            reason = str(exc)
        time.sleep(4 * 2 ** attempt)
    raise RuntimeError("unreachable")


def previous_days(path):
    try:
        with open(path, encoding="utf-8") as fh:
            old = json.load(fh)
        start = datetime.date.fromisoformat(old["start"])
        return {(start + datetime.timedelta(days=i)).isoformat(): c for i, c in enumerate(old["counts"])}
    except (OSError, ValueError, KeyError, TypeError):
        return {}


def parse_calendar(html):
    cells = {}
    for tag in re.findall(r"<td\b[^>]*>", html):
        date = re.search(r'data-date="(\d{4}-\d{2}-\d{2})"', tag)
        cid = re.search(r'\bid="([^"]+)"', tag)
        level = re.search(r'data-level="(\d)"', tag)
        if date and cid:
            cells[cid.group(1)] = [date.group(1), None, int(level.group(1)) if level else 0]
    for cid, text in re.findall(r'<tool-tip\b[^>]*\bfor="([^"]+)"[^>]*>([^<]*)</tool-tip>', html):
        if cid in cells:
            m = re.match(r"\s*(\d+) contributions?", text)
            cells[cid][1] = int(m.group(1)) if m else 0
    return {d: (c if c is not None else lvl) for d, c, lvl in cells.values()}


def fetch_graphql_year(user, year, token):
    q = """query($login:String!,$from:DateTime!,$to:DateTime!){
      user(login:$login){contributionsCollection(from:$from,to:$to){
        contributionCalendar{weeks{contributionDays{date contributionCount}}}
      }}
    }"""
    req = urllib.request.Request(
        "https://api.github.com/graphql",
        data=json.dumps({
            "query": q,
            "variables": {"login": user, "from": f"{year}-01-01T00:00:00Z", "to": f"{year}-12-31T23:59:59Z"},
        }).encode(),
        headers={"Authorization": f"Bearer {token}", "Content-Type": "application/json", "User-Agent": "vishnu-skyline"},
    )
    data = json.loads(urllib.request.urlopen(req, timeout=30).read().decode("utf-8"))
    weeks = data["data"]["user"]["contributionsCollection"]["contributionCalendar"]["weeks"]
    return {d["date"]: d["contributionCount"] for w in weeks for d in w["contributionDays"]}


def fetch_all(user, previous=None):
    previous = previous or {}
    base = f"https://github.com/users/{user}/contributions"
    profile_tok = os.environ.get("PROFILE_TOKEN")
    try:
        latest = parse_calendar(_get(base))
        if len(latest) < 300:
            raise ValueError(f"calendar parse found only {len(latest)} days")
        today = max(latest)
    except Exception:
        latest, today = {}, datetime.datetime.now(datetime.timezone.utc).date().isoformat()
    this_year = int(today[:4])
    first_year = int(min(previous)[:4]) if previous else this_year - 3
    try:
        created = json.loads(_get(f"https://api.github.com/users/{user}", "application/vnd.github+json"))["created_at"]
        first_year = int(created[:4])
    except Exception:
        pass

    days = {}
    for year in range(first_year, this_year + 1):
        try:
            got = fetch_graphql_year(user, year, profile_tok) if profile_tok else parse_calendar(_get(f"{base}?from={year}-01-01&to={year}-12-31"))
            days.update({d: c for d, c in got.items() if d.startswith(str(year))})
        except Exception:
            if year == this_year and not latest and not profile_tok:
                raise
            days.update({d: c for d, c in previous.items() if d.startswith(str(year))})
    if not profile_tok:
        days.update(latest)
    return {d: c for d, c in days.items() if d <= today}, today


def series(days, start, end):
    out, d = [], start
    while d <= end:
        k = d.isoformat()
        out.append((k, days.get(k, 0)))
        d += datetime.timedelta(days=1)
    return out


def stats(rows):
    total = sum(c for _, c in rows)
    active = sum(1 for _, c in rows if c)
    best = run = 0
    for _, c in rows:
        run = run + 1 if c else 0
        best = max(best, run)
    top = max(rows, key=lambda r: r[1]) if rows else ("", 0)
    return {"total": total, "active": active, "streak": best, "top": top}


def nice_day(iso):
    d = datetime.date.fromisoformat(iso)
    return f"{MONTHS[d.month - 1]} {d.day}"


def level_of(c, maxc):
    if c <= 0:
        return -1
    return min(4, int(math.ceil(c / maxc * 5)) - 1)


def render(rows, heading, note, narrow=False):
    W, H = (460, 0) if narrow else (1000, 400)
    st = stats(rows)
    first = datetime.date.fromisoformat(rows[0][0])
    offset = (first.weekday() + 1) % 7
    cells = [((i + offset) // 7, (i + offset) % 7, c, ds) for i, (ds, c) in enumerate(rows)]
    nweeks = cells[-1][0] + 1
    maxc = max([c for *_, c, _ in cells] + [1])
    small = nweeks <= 16
    sp = min(34.0 if narrow else 48.0, (360.0 if narrow else 740.0) / max(nweeks - 1, 1))
    sz = sp if small else sp * 1.48
    k = round(min(1.0, sp / 12.0), 2)
    squash = 0.44
    cx, cy = W // 2, 266 if small else 258
    sway = (-22, 16) if small else (-12, 8)
    dur = 16
    spline = ".45 0 .55 1;.45 0 .55 1"

    def fx(w):
        return (w - (nweeks - 1) / 2) * sp

    def fz(d):
        return (d - 3) * sz

    def turning(inner, sign=1):
        a, b = sway[0] * sign, sway[1] * sign
        return (
            f'<g><animateTransform attributeName="transform" type="rotate" values="{a};{b};{a}" '
            f'keyTimes="0;.5;1" calcMode="spline" keySplines="{spline}" dur="{dur}s" repeatCount="indefinite"/>'
            f"{inner}</g>"
        )

    def upright(inner):
        return turning(f'<g transform="scale(1 {1 / squash:.4f})">{inner}</g>', -1)

    tile = max(3.0, min(sp * 0.42, 12.0))
    floor_empty, floor_lit, pins, labels, ticks = [], [], [], [], []
    need = max(3, math.ceil(46 / sp))
    every = math.ceil(need / 4.35)
    marks, last_month = [], None
    for w in range(nweeks):
        wk = [c for c in cells if c[0] == w]
        if not wk:
            continue
        month = datetime.date.fromisoformat(wk[-1][3]).month
        if month != last_month and (month - 1) % every == 0:
            marks.append((w, month))
        last_month = month
    if len(marks) > 1 and marks[1][0] - marks[0][0] < need:
        marks = marks[1:]
    kept = []
    for w, m in marks:
        if not kept or w - kept[-1][0] >= need:
            kept.append((w, m))
    for w, m in kept:
        x, z = fx(w), fz(6) + 0.8 * sz
        ticks.append(f"M{x:.1f} {z - 0.3 * sz:.1f}v{0.3 * sz:.1f}")
        labels.append(
            f'<g transform="translate({x:.1f} {z:.1f})">{upright(f"<text x=\"0\" y=\"12\" text-anchor=\"middle\" fill=\"{DIM}\" font-size=\"11\" class=\"m\">{MONTHS[m - 1]}</text>")}</g>'
        )

    def pin_h(c):
        return (14 + (116 if not small else 100) * (c / maxc) ** 0.6) * (0.82 if narrow else 1)

    mid = math.radians(sum(sway) / 2)
    order = sorted(cells, key=lambda c: fx(c[0]) * math.sin(mid) + fz(c[1]) * math.cos(mid))
    bw, cw, gw = 3.4 * k, 7.4 * k, 12 * k
    for w, d, c, _ in order:
        x, z = fx(w), fz(d)
        if c == 0:
            floor_empty.append(f"M{x - 1.5:.1f} {z - 1.5:.1f}h3v3h-3z")
            continue
        lv = level_of(c, maxc)
        col = LEVELS[lv]
        floor_lit.append(f'<rect x="{x - tile / 2:.1f}" y="{z - tile / 2:.1f}" width="{tile:.1f}" height="{tile:.1f}" fill="{col}" fill-opacity=".55"/>')
        h = pin_h(c)
        bar = f'<rect x="{-bw / 2:g}" y="{-h:.1f}" width="{bw:g}" height="{h:.1f}" fill="url(#bar{lv})"/>'
        cap = f'<rect x="{-cw / 2:g}" y="{-h - 2:.1f}" width="{cw:g}" height="3" fill="{col}"/>'
        glow = f'<rect x="{-gw / 2:g}" y="{-h - 3:.1f}" width="{gw:g}" height="5" fill="{col}" fill-opacity=".26"/>'
        pins.append(f'<g transform="translate({x:.1f} {z:.1f})">{upright(glow + bar + cap)}</g>')

    px0, pz0 = fx(0) - sp * 0.7, fz(0) - sz * 0.7
    pw, pd = nweeks * sp + sp * 0.4, 7 * sz + sz * 0.4
    plate = f'<rect x="{px0:.1f}" y="{pz0:.1f}" width="{pw:.1f}" height="{pd:.1f}" rx="4" fill="#09150E" stroke="{EDGE}" stroke-width="1.4"/>'
    world = plate + f'<path d="{"".join(floor_empty)}" fill="{BORDER}" opacity=".75"/>' + "".join(floor_lit) + f'<path d="{"".join(ticks)}" stroke="{EDGE}" stroke-width="1"/>' + "".join(pins) + "".join(labels)

    num = f"{st['total']:,}"
    hx = 24 if narrow else 36
    words = f"contribution{'s' if st['total'] != 1 else ''}"
    bits = [f"{st['active']} active days", f"best streak {st['streak']}d"]
    if st["top"][1] and not narrow:
        bits.append(f"peak {nice_day(st['top'][0])} ({st['top'][1]})")

    if narrow:
        head = (
            f'<text x="{hx}" y="42" fill="{AMB}" font-size="24" font-weight="700" class="m">{num}</text>'
            f'<text x="{hx}" y="62" fill="{TXT}" font-size="12" class="m">{words} {heading}</text>'
            f'<text x="{hx}" y="82" fill="{DIM}" font-size="11" class="m">{" · ".join(bits)}</text>'
        )

        def sy(a, x, z):
            return squash * (x * math.sin(a) + z * math.cos(a))

        top = bottom = 0.0
        for a in (math.radians(sway[0] + (sway[1] - sway[0]) * i / 8) for i in range(9)):
            for w, d, c, _ in cells:
                if c:
                    top = min(top, sy(a, fx(w), fz(d)) - pin_h(c) - gw / 2)
            for x in (px0, px0 + pw):
                for z in (pz0, pz0 + pd):
                    top, bottom = min(top, sy(a, x, z)), max(bottom, sy(a, x, z))
            for w, _ in kept:
                bottom = max(bottom, sy(a, fx(w), fz(6) + 0.8 * sz) + 18)
        cy = round(106 - top)
        H = round(cy + bottom + 48)
    else:
        head = (
            f'<text x="{hx}" y="46" fill="{AMB}" font-size="26" font-weight="700" class="m">{num}</text>'
            f'<text x="{hx + len(num) * 16 + 10}" y="46" fill="{TXT}" font-size="13.5" class="m">{words} {heading}</text>'
            f'<text x="{hx}" y="68" fill="{DIM}" font-size="11.5" class="m">{"  ·  ".join(bits)}</text>'
        )

    lx = W - hx - 140
    legend = f'<text x="{lx}" y="{H - 22}" fill="{DIM}" font-size="11" class="m">less</text>'
    for i, col in enumerate(LEVELS):
        legend += f'<rect x="{lx + 34 + i * 15}" y="{H - 32}" width="11" height="11" rx="2" fill="{col}"/>'
    legend += f'<text x="{lx + 114}" y="{H - 22}" fill="{DIM}" font-size="11" class="m">more</text>'
    hint = "" if narrow else f'<text x="{hx}" y="{H - 22}" fill="{GRN}" font-size="11.5" class="m">{note}</text>'

    defs = (
        f'<pattern id="sc" width="4" height="4" patternUnits="userSpaceOnUse"><rect width="4" height="1.1" fill="#0D1F14" opacity=".55"/></pattern>'
        + "".join(
            f'<linearGradient id="bar{i}" x1="0" y1="1" x2="0" y2="0"><stop offset="0" stop-color="{c}" stop-opacity=".18"/><stop offset="1" stop-color="{c}"/></linearGradient>'
            for i, c in enumerate(LEVELS)
        )
    )
    css = f".m{{font-family:{MONO}}}"
    body = (
        f'<rect width="{W}" height="{H}" rx="14" fill="{BG}"/>'
        f'<rect width="{W}" height="{H}" rx="14" fill="url(#sc)"/>'
        f'<rect x=".5" y=".5" width="{W - 1}" height="{H - 1}" rx="14" fill="none" stroke="{BORDER}"/>'
        + head
        + f'<g transform="translate({cx} {cy}) scale(1 {squash})">{turning(world)}</g>'
        + legend
        + hint
    )
    title = f"{st['total']} contributions {heading}"
    desc = f"3D skyline of Vishnu's GitHub contributions {heading}: {st['active']} active days, best streak {st['streak']} days."
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" '
        f'aria-labelledby="t d"><title id="t">{title}</title><desc id="d">{desc}</desc><style>{css}</style><defs>{defs}</defs>{body}</svg>\n'
    ), st


def ranges(days, today_iso):
    today = datetime.date.fromisoformat(today_iso)
    out = [
        ("last-12-months", "in the last 12 months", series(days, today - datetime.timedelta(days=364), today)),
        ("last-30-days", "in the last 30 days", series(days, today - datetime.timedelta(days=29), today)),
        ("last-90-days", "in the last 90 days", series(days, today - datetime.timedelta(days=89), today)),
    ]
    for y in sorted({int(d[:4]) for d in days}, reverse=True):
        start, end = datetime.date(y, 1, 1), min(datetime.date(y, 12, 31), today)
        rows = series(days, start, end)
        if y < today.year and not any(c for _, c in rows):
            continue
        out.append((str(y), f"in {y}" if y < today.year else f"in {y} so far", rows))
    return out


def readme_block(made):
    labels = {"last-30-days": "Last 30 days", "last-90-days": "Last 90 days"}

    def picture(key, alt, pad):
        return [
            f"{pad}<picture>",
            f'{pad}  <source media="(max-width: 600px)" srcset="{RAW}/art/skyline/{key}-narrow.svg" />',
            f'{pad}  <img src="{RAW}/art/skyline/{key}.svg" alt="{alt}" width="100%" />',
            f"{pad}</picture>",
        ]

    lines = [
        "<!-- skyline:start -->",
        '<p align="center">',
        f'  <a href="{PAGE}" title="Open interactive 3D Skyline: orbit, zoom and inspect any date">',
        *picture("last-12-months", f'{made[0][2]["total"]} contributions in the last 12 months as a rotating 3D skyline', "    "),
        "  </a>",
        "</p>",
        "",
    ]

    def group(summary, items):
        out = ['<details name="skyline-range">', f"<summary>{summary}</summary>", "<br />"]
        for key, heading, st in items:
            out += ['<p align="center">', *picture(key, f'{st["total"]} contributions {heading} as a 3D skyline', "  "), "</p>"]
        return out + ["</details>", ""]

    recent = [m for m in made[1:] if m[0] in labels]
    years = [m for m in made[1:] if m[0] not in labels]
    for key, heading, st in recent:
        n = st["total"]
        lines += group(f"<b>📅 {labels[key]}</b> · {n:,} contribution{'s' if n != 1 else ''}", [(key, heading, st)])
    if years:
        span = years[0][0] if len(years) == 1 else f"{years[-1][0]} to {years[0][0]}"
        lines += group(f"<b>🗓️ Year by year</b> · {span}", years)
    lines.append("<!-- skyline:end -->")
    return "\n".join(lines)


def main():
    user = os.environ.get("GH_USER", "Vishnu-vashishth")
    prev = previous_days(DATA_PATH)
    days, today = fetch_all(user, prev)
    if prev and sum(prev.values()) > 200 and sum(days.values()) < 100:
        print("Skipping skyline overwrite: token only sees public contributions while existing data has private history.")
        return
    out_dir = os.path.join(ROOT, "art", "skyline")
    os.makedirs(out_dir, exist_ok=True)
    made = []
    for key, heading, rows in ranges(days, today):
        note = "click to orbit &amp; inspect in 3D →" if key == "last-12-months" else "open 3D explorer for any range"
        for narrow in (False, True):
            svg_text, st = render(rows, heading, note, narrow)
            with open(os.path.join(out_dir, f"{key}{'-narrow' if narrow else ''}.svg"), "w", encoding="utf-8") as fh:
                fh.write(svg_text)
        made.append((key, heading, st))

    start = min(days)
    span = (datetime.date.fromisoformat(today) - datetime.date.fromisoformat(start)).days + 1
    counts = [days.get((datetime.date.fromisoformat(start) + datetime.timedelta(days=i)).isoformat(), 0) for i in range(span)]
    os.makedirs(os.path.dirname(DATA_PATH), exist_ok=True)
    with open(DATA_PATH, "w", encoding="utf-8") as fh:
        json.dump({"user": user, "updated": today, "start": start, "total": sum(counts), "counts": counts}, fh, separators=(",", ":"))
        fh.write("\n")

    readme = os.environ.get("README", os.path.join(ROOT, "README.md"))
    if os.path.exists(readme):
        text = open(readme, encoding="utf-8").read()
        new, n = re.subn(r"<!-- skyline:start -->.*?<!-- skyline:end -->", lambda _: readme_block(made), text, flags=re.S)
        if n and new != text:
            with open(readme, "w", encoding="utf-8") as fh:
                fh.write(new)
            print("README skyline section updated")


if __name__ == "__main__":
    main()
