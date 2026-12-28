"""Refresh the live widgets on the profile README.

Writes every widget into OUT_DIR. The workflow publishes that folder as the
single commit of the `live` branch, so main never grows from daily updates.

Runs in GitHub Actions once a day. Each widget is independent: if one source
fails, the others still update and the old file for the failed one stays.
"""
import datetime as dt
import html
import io
import json
import os
import re
import sys
import time
import urllib.parse
import urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
LIVE = os.environ.get("OUT_DIR") or os.path.join(ROOT, "assets", "live")
USER = os.environ.get("PROFILE_USER", "hansvier")
WIB = dt.timezone(dt.timedelta(hours=7))

MONO = "ui-monospace,SFMono-Regular,Menlo,Consolas,'Liberation Mono',monospace"
SANS = "-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif"
PANEL, PANEL2, LINE = "#0f1d2b", "#132433", "#1f3546"
TEAL, AMBER, ORANGE, BLUE = "#68D6D2", "#E9C56B", "#E9A354", "#9fb8ff"
VIOLET = "#A99CFF"
TEXT, MUTED = "#E8EEF3", "#93A8B8"


def esc(t):
    return html.escape(str(t), quote=True)


def get_json(url, headers=None):
    req = urllib.request.Request(url, headers={"User-Agent": "profile-widgets", **(headers or {})})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)


def get_bytes(url):
    req = urllib.request.Request(url, headers={"User-Agent": "profile-widgets"})
    with urllib.request.urlopen(req, timeout=60) as r:
        return r.read()


def write(name, text):
    with open(os.path.join(LIVE, name), "w", encoding="utf-8") as f:
        f.write(text)


def card(title, badge, body, height=200):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="432" height="{height}" viewBox="0 0 432 {height}" role="img" aria-labelledby="t">
<title id="t">{esc(title)}</title>
<rect x=".5" y=".5" width="431" height="{height-1}" rx="10" fill="{PANEL}" stroke="{LINE}"/>
<text x="20" y="34" font-family="{MONO}" font-size="13" font-weight="700" fill="{TEXT}">{esc(title)}</text>
<text x="412" y="34" text-anchor="end" font-family="{MONO}" font-size="11" fill="{MUTED}">{esc(badge)}</text>
<path d="M20 50.5h392" stroke="{LINE}"/>
{body}
</svg>'''


# ---------------- GitHub stats ----------------
def stats():
    token = os.environ.get("GITHUB_TOKEN", "")
    h = {"Accept": "application/vnd.github+json"}
    if token:
        h["Authorization"] = f"Bearer {token}"
    repos, page = [], 1
    while True:
        batch = get_json(f"https://api.github.com/users/{USER}/repos?type=owner&per_page=100&page={page}", h)
        repos += batch
        if len(batch) < 100:
            break
        page += 1
    own = [r for r in repos if not r.get("fork")]
    stars = sum(r.get("stargazers_count", 0) for r in own)
    langs = {}
    for r in own:
        for k, v in get_json(r["languages_url"], h).items():
            langs[k] = langs.get(k, 0) + v
    year = dt.datetime.now(WIB).year
    q = urllib.parse.quote(f"author:{USER} committer-date:>={year}-01-01")
    try:
        commits = get_json(f"https://api.github.com/search/commits?q={q}&per_page=1", h).get("total_count", 0)
    except Exception as e:  # search API can be rate limited; keep going
        print("commit search failed:", e, file=sys.stderr)
        commits = None
    total = sum(langs.values()) or 1
    top = sorted(langs.items(), key=lambda kv: -kv[1])[:4]
    colors = [TEAL, AMBER, ORANGE, BLUE]
    rows = [("public repos", len(own)), (f"commits in {year}", "n/a" if commits is None else commits), ("stars", stars)]
    body = ""
    for i, (k, v) in enumerate(rows):
        y = 78 + i * 22
        body += (f'<text x="20" y="{y}" font-family="{MONO}" font-size="12" fill="{MUTED}">{esc(k)}</text>'
                 f'<text x="412" y="{y}" text-anchor="end" font-family="{MONO}" font-size="12" fill="{TEXT}">{esc(v)}</text>')
    x = 20.0
    legend, lx = "", 20.0
    for i, (name, n) in enumerate(top):
        wdt = 392 * n / total
        body += f'<rect x="{x:.1f}" y="146" width="{max(wdt, 2):.1f}" height="8" fill="{colors[i]}"/>'
        x += wdt
        label = f"{name[:12]} {100*n/total:.0f}%"
        if lx + 13 + len(label) * 6.8 > 420:
            break
        legend += (f'<circle cx="{lx+4:.0f}" cy="176" r="4" fill="{colors[i]}"/>'
                   f'<text x="{lx+13:.0f}" y="180" font-family="{MONO}" font-size="11" fill="{MUTED}">{esc(label)}</text>')
        lx += 13 + len(label) * 6.8 + 14
    if not top:
        legend = f'<text x="20" y="180" font-family="{MONO}" font-size="11" fill="{MUTED}">no public code yet</text>'
    write("stats.svg", card("gh-stats", "auto · daily", body + legend))


# ---------------- Batam weather ----------------
WMO = {0: "clear sky", 1: "mostly clear", 2: "partly cloudy", 3: "overcast", 45: "fog", 48: "fog",
       51: "light drizzle", 53: "drizzle", 55: "heavy drizzle", 61: "light rain", 63: "rain", 65: "heavy rain",
       80: "rain showers", 81: "rain showers", 82: "violent showers", 95: "thunderstorm", 96: "thunderstorm", 99: "thunderstorm"}
SUN = "M12 4V2 M12 22v-2 M4 12H2 M22 12h-2 M5.6 5.6 4.2 4.2 M19.8 19.8l-1.4-1.4 M5.6 18.4l-1.4 1.4 M19.8 4.2l-1.4 1.4 M16 12a4 4 0 1 1-8 0 4 4 0 0 1 8 0z"
CLOUD = "M7 19h10a4 4 0 0 0 0-8 5.5 5.5 0 0 0-10.6 1.5A3.3 3.3 0 0 0 7 19z"
RAIN = CLOUD + " M9 21.5v.5 M13 21.5v.5"
STORM = CLOUD + " M12 14l-2 4h4l-2 4"


def weather():
    url = ("https://api.open-meteo.com/v1/forecast?latitude=1.13&longitude=104.05"
           "&current=temperature_2m,relative_humidity_2m,weather_code,wind_speed_10m&timezone=Asia%2FJakarta")
    c = get_json(url)["current"]
    code = int(c["weather_code"])
    cond = WMO.get(code, "mixed weather")
    icon = SUN if code <= 1 else STORM if code >= 95 else RAIN if code >= 51 else CLOUD
    hum = round(c["relative_humidity_2m"])
    quip = "humid as always" if hum >= 75 else "dry day, rare one"
    stamp = dt.datetime.now(WIB).strftime("%d %b %Y · %H.%M WIB")
    body = (f'<g transform="translate(20 70) scale(2)" fill="none" stroke="{AMBER}" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"><path d="{icon}"/></g>'
            f'<text x="84" y="102" font-family="{SANS}" font-size="34" font-weight="700" fill="{TEXT}">{round(c["temperature_2m"])}°C</text>'
            f'<text x="190" y="88" font-family="{MONO}" font-size="12" fill="{TEXT}">{esc(cond)}</text>'
            f'<text x="190" y="108" font-family="{MONO}" font-size="12" fill="{MUTED}">humidity {hum}% · wind {round(c["wind_speed_10m"])} km/h</text>'
            f'<text x="20" y="152" font-family="{SANS}" font-size="12" font-style="italic" fill="#8ea3b4">server room says: {quip}</text>'
            f'<text x="20" y="180" font-family="{MONO}" font-size="11" fill="{MUTED}">{esc(stamp)} · open-meteo.com</text>')
    write("weather.svg", card("batam-weather", "auto · daily", body))


# ---------------- NASA APOD ----------------
def apod_from_api():
    key = os.environ.get("NASA_API_KEY") or "DEMO_KEY"
    last = None
    for attempt in range(3):
        try:
            return get_json(f"https://api.nasa.gov/planetary/apod?api_key={key}&thumbs=true")
        except Exception as e:  # api.nasa.gov is often briefly unavailable
            last = e
            time.sleep(10 * (attempt + 1))
    raise last


def apod_from_page(url="https://apod.nasa.gov/apod/astropix.html"):
    """Fallback: read an APOD page on apod.nasa.gov when the API is down."""
    page = get_bytes(url).decode("utf-8", "replace")
    m = re.search(r'<a href="(image/[^"]+\.(?:jpe?g|png|gif))"', page, re.I) or re.search(r'<img src="(image/[^"]+)"', page, re.I)
    t = re.search(r"<center>\s*<b>(.*?)</b>", page, re.S | re.I)
    d = re.search(r"(\d{4}) (January|February|March|April|May|June|July|August|September|October|November|December) (\d{1,2})", page)
    day = ""
    if d:
        day = dt.datetime.strptime(" ".join(d.groups()), "%Y %B %d").strftime("%Y-%m-%d")
    return {"media_type": "image" if m else "other", "url": "https://apod.nasa.gov/apod/" + m.group(1) if m else None,
            "title": re.sub(r"<[^>]+>", "", t.group(1)).strip() if t else "Astronomy Picture of the Day",
            "date": day, "copyright": "see the APOD page"}


MONTHS = "january february march april may june july august september october november december".split()


def strip_tags(t):
    return html.unescape(re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", t))).strip()


def apod_from_science():
    """Fallback: NASA's newer APOD home on science.nasa.gov."""
    page = get_bytes("https://science.nasa.gov/apod/").decode("utf-8", "replace")
    art = re.search(r"https://science\.nasa\.gov/image-article/apod-[a-z0-9-]+/", page)
    img = re.search(r"https://assets\.science\.nasa\.gov/dynamicimage/assets/science/cds/apod/[^\"'\s?]+?\.(?:jpe?g|png|gif|webp)", page, re.I)
    print("science.nasa.gov:", "article" if art else "no article", "|", "image" if img else "no image", file=sys.stderr)
    if not img:
        return {"media_type": "other"}
    title, credit, day, link = "Astronomy Picture of the Day", "see the APOD page", "", "https://science.nasa.gov/apod/"
    if art:
        link = art.group(0)
        m = re.search(r"apod-(\d{4})-([a-z]+)-(\d{1,2})-", link)
        if m and m.group(2) in MONTHS:
            day = f"{m.group(1)}-{MONTHS.index(m.group(2)) + 1:02d}-{int(m.group(3)):02d}"
        try:
            ap = get_bytes(link).decode("utf-8", "replace")
            h1 = re.search(r"<h1[^>]*>(.*?)</h1>", ap, re.S | re.I)
            if h1 and strip_tags(h1.group(1)):
                title = strip_tags(h1.group(1))
            cr = re.search(r"(?:Image\s+)?Credit[^<:]{0,40}:\s*(.*?)</(?:p|div|dd|li)>", ap, re.S | re.I)
            if cr and strip_tags(cr.group(1)):
                credit = re.split(r"\s+(?:Authors|A service of|Explanation|Tomorrow|Publications)\b", strip_tags(cr.group(1)))[0].strip(" ,;")[:80]
        except Exception as e:
            print("science.nasa.gov article read failed:", e, file=sys.stderr)
    print("science.nasa.gov picked:", title, "|", day, "|", credit, file=sys.stderr)
    return {"media_type": "image", "url": img.group(0) + "?w=1600&fit=clip", "title": title,
            "date": day, "copyright": credit, "link": link}


def apod():
    d = {}
    for name, source in (("api.nasa.gov", apod_from_api), ("science.nasa.gov", apod_from_science), ("apod.nasa.gov", apod_from_page)):
        try:
            d = source()
        except Exception as e:
            print(f"APOD source {name} failed: {e}", file=sys.stderr)
            continue
        if d.get("url") if d.get("media_type") == "image" else d.get("thumbnail_url"):
            break
    img_url = d.get("url") if d.get("media_type") == "image" else d.get("thumbnail_url")
    if not img_url:
        # Today's APOD is a video with no preview: show the most recent picture instead.
        today = dt.datetime.now(dt.timezone(dt.timedelta(hours=-5))).date()
        for back in range(1, 8):
            day = today - dt.timedelta(days=back)
            try:
                older = apod_from_page(f"https://apod.nasa.gov/apod/ap{day:%y%m%d}.html")
            except Exception as e:
                print(f"APOD {day} page failed: {e}", file=sys.stderr)
                continue
            if older.get("url"):
                d, img_url = older, older["url"]
                break
    if not img_url:
        print("No APOD picture found this week; keeping the current one", file=sys.stderr)
        return
    from PIL import Image
    im = Image.open(io.BytesIO(get_bytes(img_url))).convert("RGB")
    if im.width > 1200:
        im = im.resize((1200, round(im.height * 1200 / im.width)))
    im.save(os.path.join(LIVE, "apod.jpg"), "JPEG", quality=82, optimize=True, progressive=True)
    title = re.sub(r"[\[\]`*_|<>]", "", d.get("title", "Astronomy Picture of the Day")).strip()
    credit = re.sub(r"[\[\]`*_|<>]", "", (d.get("copyright") or "NASA").replace("\n", " ")).strip()
    day = d.get("date", "")
    video = " · today's APOD is a video, this is its preview" if d.get("media_type") != "image" else ""
    t = title if len(title) <= 64 else title[:61].rstrip() + "..."
    meta = f"{day} · image credit: {credit}{video}"
    if len(meta) > 110:
        meta = meta[:107].rstrip() + "..."
    write("apod-caption.svg", f'''<svg xmlns="http://www.w3.org/2000/svg" width="880" height="64" viewBox="0 0 880 64" role="img" aria-labelledby="t">
<title id="t">{esc(title)}. {esc(meta)}</title>
<rect x=".5" y=".5" width="879" height="63" rx="10" fill="{PANEL}" stroke="{LINE}"/>
<text x="20" y="28" font-family="{SANS}" font-size="15" font-weight="600" fill="{TEXT}">{esc(t)}</text>
<text x="20" y="49" font-family="{MONO}" font-size="11" fill="{MUTED}">{esc(meta)}</text>
<text x="860" y="28" text-anchor="end" font-family="{MONO}" font-size="11" fill="{VIOLET}">NASA APOD</text>
</svg>''')


# ---------------- NASA EPIC: whole Earth from DSCOVR ----------------
def epic():
    items = get_json("https://epic.gsfc.nasa.gov/api/natural")
    if not items:
        raise RuntimeError("EPIC returned no images today")
    it = items[len(items) // 2]  # a frame from the middle of the day
    stamp = dt.datetime.strptime(it["date"], "%Y-%m-%d %H:%M:%S")
    url = f"https://epic.gsfc.nasa.gov/archive/natural/{stamp:%Y/%m/%d}/jpg/{it['image']}.jpg"
    from PIL import Image
    im = Image.open(io.BytesIO(get_bytes(url))).convert("RGB")
    side = 300
    m = int(min(im.size) * 0.06)  # trim some of the empty space around the disc
    im = im.crop((m, m, im.width - m, im.height - m)).resize((side, side))
    buf = io.BytesIO()
    im.save(buf, "JPEG", quality=80, optimize=True)
    b64 = __import__("base64").b64encode(buf.getvalue()).decode()
    when = stamp.replace(tzinfo=dt.timezone.utc).astimezone(WIB).strftime("%d %b %Y · %H.%M WIB")
    body = (f'<clipPath id="e"><rect x="20" y="62" width="124" height="124" rx="8"/></clipPath>'
            f'<image href="data:image/jpeg;base64,{b64}" x="20" y="62" width="124" height="124" clip-path="url(#e)"/>'
            f'<text x="166" y="88" font-family="{SANS}" font-size="15" font-weight="600" fill="{TEXT}">Earth, seen from L1</text>'
            f'<text x="166" y="110" font-family="{MONO}" font-size="12" fill="{MUTED}">DSCOVR · 1.5 million km away</text>'
            f'<text x="166" y="140" font-family="{SANS}" font-size="12" font-style="italic" fill="#8ea3b4">somewhere down there: Batam</text>'
            f'<text x="166" y="180" font-family="{MONO}" font-size="11" fill="{MUTED}">{esc(when)} · NASA EPIC</text>')
    write("epic.svg", card("earth-from-l1", "auto · daily", body))


# ---------------- Moon phase over Batam (computed, no server) ----------------
SYNODIC = 29.530588853
NEW_MOON = dt.datetime(2000, 1, 6, 18, 14, tzinfo=dt.timezone.utc)
PHASES = ["new moon", "waxing crescent", "first quarter", "waxing gibbous",
          "full moon", "waning gibbous", "last quarter", "waning crescent"]


def moon_shape(age, cx, cy, r):
    """Path of the lit part of the moon for a given age in days."""
    import math
    f = age / SYNODIC
    k = math.cos(2 * math.pi * f)  # 1 = new, -1 = full
    rx = abs(k) * r
    waxing = f < 0.5
    outer = 1 if waxing else 0  # lit limb on the right while waxing
    sweep_term = (0 if k > 0 else 1) if waxing else (1 if k > 0 else 0)
    top, bot = f"{cx} {cy - r}", f"{cx} {cy + r}"
    return f"M {top} A {r} {r} 0 0 {outer} {bot} A {rx:.2f} {r} 0 0 {sweep_term} {top} Z"


def moon(now=None):
    import math
    now = now or dt.datetime.now(dt.timezone.utc)
    age = ((now - NEW_MOON).total_seconds() / 86400) % SYNODIC
    lit = (1 - math.cos(2 * math.pi * age / SYNODIC)) / 2
    name = PHASES[int((age / SYNODIC) * 8 + 0.5) % 8]
    to_full = (SYNODIC / 2 - age) % SYNODIC
    to_new = (SYNODIC - age) % SYNODIC
    nxt, days = ("full moon", to_full) if to_full < to_new else ("new moon", to_new)
    when = (now + dt.timedelta(days=days)).astimezone(WIB).strftime("%d %b")
    cx, cy, r = 82, 124, 52
    body = (f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#1a2d3d"/>'
            f'<path d="{moon_shape(age, cx, cy, r)}" fill="#e9e4d4"/>'
            f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="#2a4157"/>'
            f'<text x="166" y="88" font-family="{SANS}" font-size="15" font-weight="600" fill="{TEXT}">{esc(name.capitalize())}</text>'
            f'<text x="166" y="110" font-family="{MONO}" font-size="12" fill="{MUTED}">{lit*100:.0f}% lit · day {age:.0f} of 29.5</text>'
            f'<text x="166" y="140" font-family="{SANS}" font-size="12" font-style="italic" fill="#8ea3b4">next {nxt}: {esc(when)}</text>'
            f'<text x="166" y="180" font-family="{MONO}" font-size="11" fill="{MUTED}">over Batam · computed, no server</text>')
    write("moon.svg", card("moon-over-batam", "auto · daily", body))


if __name__ == "__main__":
    os.makedirs(LIVE, exist_ok=True)
    failed = []
    for job in (stats, weather, apod, epic, moon):
        try:
            job()
            print(job.__name__, "ok")
        except Exception as e:
            failed.append(job.__name__)
            print(job.__name__, "failed:", e, file=sys.stderr)
    if len(failed) == 5:
        sys.exit(1)
