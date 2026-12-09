"""3D Contribution Skyline generator for Vishnu Vashishth.

Fetches public + private contribution calendar counts from GitHub's profile
calendar endpoint (no PAT required when private contributions are shown on the
profile), renders slowly rotating 3D isometric skylines (desktop + -narrow),
writes docs/skyline/data.json for the interactive WebGL/Canvas 3D explorer,
and refreshes the <!-- skyline:start --> ... <!-- skyline:end --> block in README.md.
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

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from retro_kit import P, Text, frame, scanlines  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW = "https://raw.githubusercontent.com/Vishnu-vashishth/Vishnu-vashishth/main"
PAGE = "https://vishnu-vashishth.github.io/Vishnu-vashishth/skyline/"
DATA_PATH = os.environ.get("SKYLINE_DATA", os.path.join(ROOT, "docs", "skyline", "data.json"))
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
        wait = 4 * 2 ** attempt
        print(f"{url}: {reason}, retrying in {wait}s")
        time.sleep(wait)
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
    except Exception as exc:
        print("default calendar failed:", exc, "- using yearly calendars")
        latest, today = {}, datetime.datetime.now(datetime.timezone.utc).date().isoformat()
    this_year = int(today[:4])
    first_year = int(min(previous)[:4]) if previous else this_year - 3
    try:
        created = json.loads(_get(f"https://api.github.com/users/{user}", "application/vnd.github+json"))["created_at"]
        first_year = int(created[:4])
    except Exception as exc:
        print("could not read account creation date:", exc)

    days = {}
    for year in range(first_year, this_year + 1):
        try:
            if profile_tok:
                got = fetch_graphql_year(user, year, profile_tok)
            else:
                got = parse_calendar(_get(f"{base}?from={year}-01-01&to={year}-12-31"))
            days.update({d: c for d, c in got.items() if d.startswith(str(year))})
        except Exception as exc:
            if year == this_year and not latest and not profile_tok:
                raise RuntimeError("no fresh numbers for current year") from exc
            print("year", year, "failed:", exc)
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
    W, H = (440, 0) if narrow else (860, 410)
    T = Text("g")
    st = stats(rows)
    first = datetime.date.fromisoformat(rows[0][0])
    offset = (first.weekday() + 1) % 7
    cells = [((i + offset) // 7, (i + offset) % 7, c, ds) for i, (ds, c) in enumerate(rows)]
    nweeks = cells[-1][0] + 1
    maxc = max([c for *_, c, _ in cells] + [1])
    small = nweeks <= 16
    sp = min(32.0 if narrow else 46.0, (340.0 if narrow else 650.0) / max(nweeks - 1, 1))
    sz = sp if small else sp * 1.48
    k = round(min(1.0, sp / 12.0), 2)
    squash = 0.44
    cx, cy = W // 2, 266 if small else 260
    sway = (-24, 18) if small else (-13, 9)
    dur = 16

    def fx(w):
        return (w - (nweeks - 1) / 2) * sp

    def fz(d):
        return (d - 3) * sz

    spline = ".45 0 .55 1;.45 0 .55 1"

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

    need = max(3, math.ceil(44 / sp))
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
            f'<g transform="translate({x:.1f} {z:.1f})">{upright(T(MONTHS[m - 1], 0, 2, P["muted"], 2, "middle"))}</g>'
        )

    def pin_h(c):
        return (14 + (116 if not small else 102) * (c / maxc) ** 0.6) * (0.82 if narrow else 1)

    mid = math.radians(sum(sway) / 2)
    order = sorted(cells, key=lambda c: fx(c[0]) * math.sin(mid) + fz(c[1]) * math.cos(mid))
    bw, cw, gw = 3.2 * k, 7.2 * k, 12 * k
    for w, d, c, _ in order:
        x, z = fx(w), fz(d)
        if c == 0:
            floor_empty.append(f"M{x - 1.5:.1f} {z - 1.5:.1f}h3v3h-3z")
            continue
        lv = level_of(c, maxc)
        col = LEVELS[lv]
        floor_lit.append(
            f'<rect x="{x - tile / 2:.1f}" y="{z - tile / 2:.1f}" width="{tile:.1f}" height="{tile:.1f}" fill="{col}" fill-opacity=".55"/>'
        )
        h = pin_h(c)
        # Pins start full-height at t=0 so reduced-motion / static readers always see the full skyline.
        bar = f'<rect x="{-bw / 2:g}" y="{-h:.1f}" width="{bw:g}" height="{h:.1f}" fill="url(#bar{lv})"/>'
        cap = f'<rect x="{-cw / 2:g}" y="{-h - 2:.1f}" width="{cw:g}" height="3" fill="{col}"/>'
        glow = f'<rect x="{-gw / 2:g}" y="{-h - 3:.1f}" width="{gw:g}" height="5" fill="{col}" fill-opacity=".28"/>'
        pins.append(f'<g transform="translate({x:.1f} {z:.1f})">{upright(glow + bar + cap)}</g>')

    px0, pz0 = fx(0) - sp * 0.7, fz(0) - sz * 0.7
    pw, pd = nweeks * sp + sp * 0.4, 7 * sz + sz * 0.4
    plate = (
        f'<rect x="{px0:.1f}" y="{pz0:.1f}" width="{pw:.1f}" height="{pd:.1f}" '
        f'fill="#09150E" stroke="{P["edge"]}" stroke-width="1.5"/>'
    )
    world = (
        plate
        + f'<path d="{"".join(floor_empty)}" fill="{P["dim"]}" opacity=".75"/>'
        + "".join(floor_lit)
        + f'<path d="{"".join(ticks)}" stroke="{P["edge"]}" stroke-width="1"/>'
        + "".join(pins)
        + "".join(labels)
    )

    num = f"{st['total']:,}"
    hx = 22 if narrow else 30
    words = f"contribution{'s' if st['total'] != 1 else ''}"
    head = T(num, hx, 20, P["amber"], 3)
    bits = [
        f"{st['active']} active day{'s' if st['active'] != 1 else ''}",
        f"best streak {st['streak']}d",
    ]
    if narrow:
        head += T(words, hx + T.width(num, 3) + 12, 27, P["white"], 2)
        head += T(heading, hx, 50, P["green"], 2)
        for i, bit in enumerate(bits):
            head += T(bit, hx, 74 + 20 * i, P["text"], 2)
        head_bottom = 74 + 20 * (len(bits) - 1) + 14
    else:
        head += T(f"{words} {heading}", hx + T.width(num, 3) + 14, 27, P["white"], 2)
        if st["top"][1]:
            bits.append(f"peak {nice_day(st['top'][0])} ({st['top'][1]})")
        head += T("  ·  ".join(bits), hx, 56, P["text"], 2)

    if narrow:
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
                bottom = max(bottom, sy(a, fx(w), fz(6) + 0.8 * sz) + 16)
        cy = round(head_bottom + 18 - top)
        H = round(cy + bottom + 14 + 34)

    lx = W - hx - (T.width("less", 2) + 5 * 16 + T.width("more", 2) + 20)
    legend = T("less", lx, H - 32, P["muted"], 2)
    for i, col in enumerate(LEVELS):
        legend += f'<rect x="{lx + T.width("less", 2) + 10 + i * 16}" y="{H - 33}" width="12" height="12" fill="{col}"/>'
    legend += T("more", lx + T.width("less", 2) + 10 + 5 * 16 + 4, H - 32, P["muted"], 2)
    hint = "" if narrow else T(note, 30, H - 32, P["green"], 2)

    defs = (
        scanlines(W, H)
        + T.defs()
        + "".join(
            f'<linearGradient id="bar{i}" x1="0" y1="1" x2="0" y2="0">'
            f'<stop offset="0" stop-color="{c}" stop-opacity=".18"/>'
            f'<stop offset="1" stop-color="{c}"/></linearGradient>'
            for i, c in enumerate(LEVELS)
        )
    )
    body = (
        frame(2, 2, W - 8, H - 8, P["bg"], P["edge"], shadow=P["black"])
        + f'<rect x="8" y="8" width="{W - 20}" height="{H - 20}" fill="url(#sc)"/>'
        + head
        + f'<g transform="translate({cx} {cy}) scale(1 {squash})">{turning(world)}</g>'
        + legend
        + hint
    )
    title = f"{st['total']} contributions {heading}"
    desc = (
        f"Rotating 3D skyline of Vishnu's GitHub contributions {heading}: "
        f"{st['active']} active days, best streak {st['streak']} days."
    )
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" '
        f'aria-labelledby="t d"><title id="t">{title}</title><desc id="d">{desc}</desc><defs>{defs}</defs>'
        f'<g shape-rendering="crispEdges">{body}</g></svg>\n'
    ), st


def ranges(days, today_iso):
    today = datetime.date.fromisoformat(today_iso)
    out = [
        ("last-12-months", "in the last 12 months", series(days, today - datetime.timedelta(days=364), today)),
        ("last-30-days", "in the last 30 days", series(days, today - datetime.timedelta(days=29), today)),
        ("last-90-days", "in the last 90 days", series(days, today - datetime.timedelta(days=89), today)),
    ]
    years = sorted({int(d[:4]) for d in days})
    for y in reversed(years):
        start, end = datetime.date(y, 1, 1), min(datetime.date(y, 12, 31), today)
        rows = series(days, start, end)
        if y < today.year and not any(c for _, c in rows):
            continue
        label = f"in {y}" if y < today.year else f"in {y} so far"
        out.append((str(y), label, rows))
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
        f'  <a href="{PAGE}" title="Open in interactive 3D: orbit, zoom and inspect any date">',
        *picture(
            "last-12-months",
            f'{made[0][2]["total"]} contributions in the last 12 months as a rotating 3D skyline',
            "    ",
        ),
        "  </a>",
        "</p>",
        "",
        '<p align="center">',
        f'  <a href="{PAGE}" title="Open interactive 3D Skyline Explorer"><img src="{RAW}/art/pixel/btn-3d.svg" alt="Open in 3D" height="30" /></a>',
        "</p>",
        "",
    ]

    def group(summary, items):
        out = ['<details name="skyline-range">', f"<summary>{summary}</summary>", "<br />"]
        for key, heading, st in items:
            out += [
                '<p align="center">',
                *picture(key, f'{st["total"]} contributions {heading} as a 3D skyline', "  "),
                "</p>",
            ]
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
        note = "click to orbit in 3D ->" if key == "last-12-months" else "open 3D explorer for any range"
        for narrow in (False, True):
            svg_text, st = render(rows, heading, note, narrow)
            with open(os.path.join(out_dir, f"{key}{'-narrow' if narrow else ''}.svg"), "w", encoding="utf-8") as fh:
                fh.write(svg_text)
        made.append((key, heading, st))
        print(f"{key}: {st['total']} contributions, {st['active']} active days")

    start = min(days)
    span = (datetime.date.fromisoformat(today) - datetime.date.fromisoformat(start)).days + 1
    counts = [
        days.get((datetime.date.fromisoformat(start) + datetime.timedelta(days=i)).isoformat(), 0)
        for i in range(span)
    ]
    os.makedirs(os.path.dirname(DATA_PATH), exist_ok=True)
    with open(DATA_PATH, "w", encoding="utf-8") as fh:
        json.dump(
            {"user": user, "updated": today, "start": start, "total": sum(counts), "counts": counts},
            fh,
            separators=(",", ":"),
        )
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
