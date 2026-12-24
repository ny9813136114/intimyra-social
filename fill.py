#!/usr/bin/env python3
"""Keep social/queue/ filled: one carousel spec per day, English and Hindi in turn, from the articles in
https://intimyra.com/post-sitemap.xml.

Usage: /usr/bin/python3 fill.py [days]   add posts until [days] (default 30) are waiting, then render the new ones
       /usr/bin/python3 fill.py check    test the live site + renderer on one EN and one HI article, save nothing
       /usr/bin/python3 fill.py refresh rebuild the waiting generated posts from their live articles (same dates)
       /usr/bin/python3 fill.py reel <id> <article url> <YYYY-MM-DD> "<title>" ["words in a key point" ...]
                                        queue social/media/<id>/reel.mp4 + cover.jpg on that day (later posts move one day);
                                        it waits with "needs_owner" until the owner has watched it
       /usr/bin/python3 fill.py mix             Reels Sunday to Thursday, carousels Friday and Saturday
       /usr/bin/python3 fill.py verify   compare every queued generated post with its live article

No text is written by AI or by this script beyond fixed labels: every point is a "Key points" bullet of the article,
word for word, and the sources are the article's own "Sources" list. Covers come from social/covers.json (questions
or topic names, no claims) or, for an article that is not listed there, from the article title.
social/skip.json lists articles that are not posted, with the reason.
"""
import datetime as dt, html, json, os, re, subprocess, sys, time, urllib.request

SITE = "https://intimyra.com"
Q, PUB = "social/queue", "social/published"
IST = dt.timezone(dt.timedelta(hours=5, minutes=30))
PAIR_GAP = 14      # days between the English and the Hindi post on the same topic
REPEAT_AFTER = 120  # when every article has been used, the oldest may come again after this many days
BANNED = re.compile(r"medically reviewed|doctor[- ]reviewed|डॉक्टर द्वारा (जाँचा|समीक्षित)", re.I)
# Bullets that only make sense on the page itself
PAGE_ONLY = re.compile(r"\b(below|above|this page|this guide|our|calculator|chart|table)\b|नीचे दि|ऊपर दि|हमार|कैलकुलेटर|इस पेज|इस गाइड|टेबल|चार्ट", re.I)
URGENT = re.compile(r"emergency|urgent|doctor|इमरजेंसी|तुरंत|डॉक्टर", re.I)

# slug pattern -> (EN kicker, HI kicker, hashtags)
TOPICS = [
    (r"thyroid", "Thyroid", "थायरॉइड", "#thyroid #thyroidhealth #womenshealth"),
    (r"pcos|pcod", "PCOS", "PCOS", "#pcos #pcod #womenshealth"),
    (r"menopause", "Menopause", "मेनोपॉज़", "#menopause #perimenopause #womenshealth"),
    (r"i-pill|emergency-pill|unwanted-72", "Emergency pill", "इमरजेंसी पिल", "#emergencycontraception #contraception #reproductivehealth"),
    (r"vasectomy|tubectomy|pull-out|precum|safe-period|condom", "Contraception", "गर्भनिरोध", "#contraception #familyplanning #safersex"),
    (r"sperm|azoospermia|amh|iui", "Fertility", "फर्टिलिटी", "#fertility #ttc #reproductivehealth"),
    (r"testicle|frenulum|night-fall|hastmaithun|masturbation|erectile|ejaculation|shighrapatan", "Men's health", "पुरुष स्वास्थ्य", "#menshealth #mythvsfact #healthawareness"),
    (r"ovulation|fertile", "Ovulation", "ओव्यूलेशन", "#ovulation #fertilewindow #ttc"),
    (r"discharge", "Vaginal health", "वैजाइनल हेल्थ", "#vaginalhealth #womenshealth #intimatehealth"),
    (r"pregnan|implantation|ectopic|due-date|delivery|miscarriage|twin", "Pregnancy", "प्रेगनेंसी", "#pregnancy #pregnancytips #ttc"),
    (r"period|cramp|spotting|breast", "Periods", "पीरियड", "#periods #periodhealth #menstrualhealth"),
    (r"", "Sexual health", "सेक्शुअल हेल्थ", "#sexualhealth #healthawareness"),
]


# One question and one "save" line per caption, picked by slug so neighbours differ. No claims here, and nothing that
# asks people to write private details or to tag friends (Meta shows such posts to fewer people).
ASK = {"hi": ["💬 इनमें से कौन सी बात आपको पहले नहीं पता थी: पहली या दूसरी?", "💬 आपने इस बारे में सबसे अजीब बात क्या सुनी है? कमेंट में लिखिए।", "💬 अगली पोस्ट किस टॉपिक पर चाहिए? कमेंट में बताइए।"],
       "en": ["💬 Which one was new to you: the first or the second?", "💬 What's the strangest thing you've heard about this? Tell us in the comments.", "💬 Which topic should we cover next? Tell us in the comments."]}
SAVE = {"hi": "📌 Save कर लीजिए, ज़रूरत पड़ने पर काम आएगा।\n➕ ऐसी जानकारी रोज़ पाने के लिए @intimyra को Follow करें।", "en": "📌 Save this so it's there when you need it.\n➕ Follow @intimyra for one clear answer every day."}
FOLLOW_FB = {"hi": "➕ ऐसी जानकारी रोज़ पाने के लिए Intimyra Page को Follow करें।", "en": "➕ Follow the Intimyra Page for one clear answer every day."}


def get(url):
    for i in range(4):
        try:
            r = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (compatible; intimyra-social)"})
            return urllib.request.urlopen(r, timeout=25).read().decode("utf-8")
        except Exception:
            if i == 3: raise
            time.sleep(5 * (i + 1))


def text(s):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", s))).strip()


NAMES = {"US CDC": "CDC", "US CDC (MMWR)": "CDC (MMWR)", "FDA": "US FDA", "Healthdirect": "healthdirect Australia", "Semen analysis": "Arab J Urol 2024",
         "MedlinePlus (US National Library of Medicine)": "MedlinePlus", "World Health Organization": "WHO"}


def source_name(s):
    """Short name of one "Sources" entry: the organisation, or first author + journal + year for a paper."""
    s = s.strip().rstrip(".")
    m = re.match(r"^(.{3,60}?) \((\d{4})\), ([^:]+)", s)  # Steiner et al. (2017), JAMA: title
    if m: return f"{m[1]}, {m[3]} {m[2]}"
    tail = re.split(r"(?<=[.?!]) ", s)[-1]
    tail = re.sub(r" \(unit conversion\)$|;.*$", "", tail)
    m = re.match(r"^((?:de )?[A-Z][\w’'-]+(?: [A-Z][a-z]+)?) [A-Z]{1,3}( et al\.|[,.])", s)  # Wilcox AJ et al. Title. BMJ 2000
    if m: return f"{m[1]}{'' if m[2] == '.' else ' et al.'}, {tail}"
    if tail != s and re.match(r"[A-Z][\w ]+ \d{4}$" if ": " in s else r"[A-Z][\w ]+( \d{4})?$", tail): return tail  # Title without author. Journal 2024
    if s.startswith("WHO laboratory manual"): return "WHO semen laboratory manual (2021)"
    name = s.split(": ")[0]
    return NAMES.get(name, name)


def article(url):
    """Title, key points and sources from the public page."""
    p = get(url)
    points = re.search(r"<h2[^>]*>\s*(?:Key points|मुख्य बातें)\s*</h2>\s*<ul[^>]*>(.*?)</ul>", p, re.S)
    src = re.search(r"<h[23][^>]*>\s*(?:Sources|स्रोत)[^<]*</h[23]>\s*<ul[^>]*>(.*?)</ul>", p, re.S)
    h1 = re.search(r"<h1[^>]*>(.*?)</h1>", p, re.S)
    li = lambda m: re.findall(r"<li[^>]*>(.*?)</li>", m[1], re.S) if m else []
    names = list(dict.fromkeys(source_name(text(x)) for x in li(src)))
    names.sort(key=lambda n: bool(re.search(r"\d{4}$", n)))  # organisations first, then papers
    return {
        "url": url, "slug": url.rstrip("/").split("/")[-1], "lang": "hi" if "/hi/" in url else "en",
        "title": text(h1[1]) if h1 else "",
        "points": [(text(x), [text(b) for b in re.findall(r"<(?:strong|b)>(.*?)</(?:strong|b)>", x, re.S)]) for x in li(points)],
        "sources": names, "page": text(re.sub(r"<(script|style)\b.*?</\1>", " ", p, flags=re.S)),
        "lead": next((t for t in map(text, re.findall(r'<p class="wp-block-paragraph">(.*?)</p>', p, re.S)) if len(t) > 80), ""),
        "pair": [u for u in re.findall(r'<link rel="alternate" href="([^"]+)" hreflang="(?:en|hi)"', p) if u != url],
    }


def pick(points):
    """3 to 5 bullets in the article's order; a "see a doctor" bullet is never the one left out."""
    ok = [p for p in points if not PAGE_ONLY.search(p[0]) and len(p[0]) <= 330]
    while len(ok) > 5:
        ok.pop(next((i for i in range(len(ok) - 1, 2, -1) if not URGENT.search(ok[i][0])), len(ok) - 1))
    return ok if len(ok) >= 3 else None


def spec_for(a, covers, post_id):
    pts = pick(a["points"])
    if not pts or not a["sources"] or not a["title"]: return None
    hi, slug = a["lang"] == "hi", a["slug"]
    _, ken, khi, tags = next(t for t in TOPICS if re.search(t[0], slug))
    cover = {"kicker": khi if hi else ken}
    if slug in covers: cover["title"] = covers[slug]
    else:
        head, _, rest = a["title"].partition(": ")
        cover["title"] = head
        if rest: cover["sub"] = rest
    names = a["sources"]
    slides = [cover] + [{"body": t, **({"highlight": b} if b else {})} for t, b in pts]
    slides.append({"title": "पूरी गाइड पढ़ें", "body": "पूरी जानकारी और फ़्री टूल: intimyra.com", "sources": names} if hi else
                  {"title": "Read the full guide", "body": "All the details and free tools at intimyra.com", "sources": names})
    intro = f"{cover['title']} 👇\n\n" + "\n\n".join("• " + t for t, _ in pts[:2])
    topic = slug.replace("-", " ")
    srcs = ("स्रोत: " if hi else "Sources: ") + "; ".join(names)
    note = ("सिर्फ़ जानकारी के लिए, डॉक्टर की सलाह नहीं। चिंता हो तो डॉक्टर से बात करें।\nEducation only, not medical advice." if hi
            else "Education only, not medical advice. If you're worried, talk to a doctor.")
    link = f"{a['url']}?utm_source=facebook&utm_medium=social&utm_campaign={slug}"
    ask = ASK[a["lang"]][sum(map(ord, slug)) % 3] + "\n" + SAVE[a["lang"]]
    ig = [intro, ask, ("🔗 पूरी गाइड + फ़्री टूल: प्रोफ़ाइल खोलें, bio के लिंक पर जाएँ (link in bio)" if hi else "🔗 Full guide + free tools: open our profile, link in bio") + f"\n🔍 Google: intimyra {topic}",
          srcs, note, " ".join((tags + (" #hindihealth #healthtipsinhindi" if hi else " #healtheducation #sexeducation")).split()[:5])]  # Instagram allows 5 hashtags
    fb = [intro, ("पूरी गाइड: " if hi else "Full guide: ") + link, ask.split("\n")[0] + "\n" + FOLLOW_FB[a["lang"]], srcs, note, " ".join(tags.split()[:3])]
    spec = {"id": post_id, "type": "carousel", "lang": a["lang"], "article": a["url"],
            "caption": "\n\n".join(ig), "fb_caption": "\n\n".join(fb), "slides": slides}
    if len(spec["caption"]) > 2200: raise SystemExit(f"{slug}: caption too long")
    if BANNED.search(json.dumps(spec, ensure_ascii=False)): raise SystemExit(f"{slug}: banned wording")
    return spec


def load(p, default):
    return json.load(open(p, encoding="utf-8")) if os.path.exists(p) else default


def specs(folder):
    return {f: load(os.path.join(folder, f), {}) for f in sorted(os.listdir(folder)) if re.match(r"\d{4}-\d\d-\d\d-.+\.json$", f)} if os.path.isdir(folder) else {}


def urls():
    u = [x for x in re.findall(r"<loc>([^<]+)</loc>", get(SITE + "/post-sitemap.xml")) if x.startswith(SITE + "/") and x.rstrip("/") not in (SITE, SITE + "/hi")]
    if not u: raise SystemExit("no articles in the sitemap")
    return u


def render(files):
    jobs = [subprocess.Popen([sys.executable, "render.py", *files[i::4]]) for i in range(4) if files[i::4]]
    if any([j.wait() for j in jobs]): raise SystemExit("rendering failed")


def reel(rid, url, day, title, *words):
    a = article(url); hi = a["lang"] == "hi"
    for x in ("reel.mp4", "cover.jpg"):
        if not os.path.exists(f"social/media/{rid}/{x}"): raise SystemExit(f"social/media/{rid}/{x} is missing")
    if any(s["id"] == rid for s in [*specs(Q).values(), *specs(PUB).values()]): raise SystemExit(f"{rid} is already queued or posted")
    points = [next(p for p, _ in a["points"] if w in p) for w in words] or [t for t, _ in pick(a["points"]) or []][:2] or re.findall(r"[^।.?!]+[।.?!]", a["lead"])[:2]
    base = spec_for({**a, "points": [(t.strip(), []) for t in (points * 3)[:3]]}, {a["slug"]: title}, rid)
    ai = "🎬 कार्टून और आवाज़ें AI से बनी हैं।" if hi else "🎬 Cartoon and voices made with AI."
    spec = {"id": rid, "type": "reel", "lang": a["lang"], "article": url, "needs_owner": "watch the video once with sound, then delete this line",
            "caption": base["caption"].replace("\n\n#", f"\n{ai}\n\n#"),
            "fb_caption": base["fb_caption"].replace(f"&utm_campaign={a['slug']}", f"&utm_campaign={a['slug']}&utm_content=reel") + "\n" + ai}
    d, move = dt.date.fromisoformat(day), []
    while (f := next((x for x in specs(Q) if x.startswith(str(d))), None)): move.append(f); d += dt.timedelta(days=1)
    for f in reversed(move): os.rename(f"{Q}/{f}", f"{Q}/{dt.date.fromisoformat(f[:10]) + dt.timedelta(days=1)}{f[10:]}")
    with open(f"{Q}/{day}-{rid}.json", "w", encoding="utf-8") as o: json.dump(spec, o, ensure_ascii=False, indent=2); o.write("\n")
    print(f"{day}: {rid} queued, {len(move)} later posts moved one day")


CAROUSEL_DAYS = (4, 5)  # Friday and Saturday: the weakest days in Buffer's 9.6 million post study. Reels get the other five.


def mix():
    """Reels from Sunday to Thursday, carousels on Friday and Saturday; when the Reels run out, a carousel every day."""
    d = specs(Q); names = sorted(d); day = dt.date.fromisoformat(names[0][:10]); order = []
    R = [f for f in names if d[f].get("type") == "reel"]; C = [f for f in names if d[f].get("type") != "reel"]
    while R or C:
        reels = R if not C or (R and (day + dt.timedelta(days=len(order))).weekday() not in CAROUSEL_DAYS) else C
        order.append(reels.pop(0))
    for f in names: os.rename(f"{Q}/{f}", f"{Q}/{f}.tmp")
    for i, f in enumerate(order): os.rename(f"{Q}/{f}.tmp", f"{Q}/{day + dt.timedelta(days=i)}{f[10:]}")
    print(f"{len(order)} posts in order, last on {day + dt.timedelta(days=len(order) - 1)}")


def fill(days):
    covers, skip = load("social/covers.json", {}), load("social/skip.json", {})
    waiting, done = specs(Q), specs(PUB)
    today = dt.datetime.now(IST).date()
    used = {}  # article url -> last date
    carousels = lambda d: [(f, s) for f, s in d.items() if s.get("type") != "reel"]
    for f, s in carousels(done) + carousels(waiting): used[s["article"]] = max(f[:10], used.get(s["article"], ""))
    day = max([today, *(dt.date.fromisoformat(f[:10]) for f in waiting)])
    last_lang = next((s.get("lang", "en") for _, s in sorted(carousels(waiting), reverse=True)), "hi")
    slug = lambda u: u.rstrip("/").split("/")[-1]
    everything = [u for u in urls() if slug(u) not in skip]
    order = {s: i for i, s in enumerate(covers)}  # articles with a cover first, in that order; then sitemap order (newest first)
    fresh = sorted((u for u in everything if u not in used), key=lambda u: order.get(slug(u), len(order)))
    new = []
    while len(waiting) + len(new) < days:
        day += dt.timedelta(days=1)
        want = "hi" if last_lang == "en" else "en"
        spec = None
        old = sorted((u for u in everything if u in used and (day - dt.date.fromisoformat(used[u])).days >= REPEAT_AFTER), key=lambda u: used[u])
        for u in sorted(fresh, key=lambda u: ("hi" if "/hi/" in u else "en") != want) + old:
            a = article(u)
            if any(x in used and abs((day - dt.date.fromisoformat(used[x])).days) < PAIR_GAP for x in a["pair"]): continue
            spec = spec_for(a, covers, a["slug"] if u not in used else f"{a['slug']}-{day:%Y%m}")
            if spec: break
            print(f"::warning::{u}: no usable Key points or Sources; not posted")
            if u in fresh: fresh.remove(u)
        if not spec: print("::warning::No article left that may be posted now."); break
        if u in fresh: fresh.remove(u)
        used[u], last_lang = str(day), spec["lang"]
        f = f"{Q}/{day}-{spec['id']}.json"
        with open(f, "w", encoding="utf-8") as o: json.dump(spec, o, ensure_ascii=False, indent=2); o.write("\n")
        new.append(f)
    render(new)
    print(f"{len(waiting)} waiting, {len(new)} added.")


def refresh():
    covers, files = load("social/covers.json", {}), []
    for f, old in specs(Q).items():
        if "lang" not in old or old["type"] == "reel": continue
        new = spec_for(article(old["article"]), covers, old["id"])
        if not new: raise SystemExit(f"{f}: the article has no usable Key points any more")
        if "needs_owner" in old: new["needs_owner"] = old["needs_owner"]
        files.append(os.path.join(Q, f))
        with open(files[-1], "w", encoding="utf-8") as o: json.dump(new, o, ensure_ascii=False, indent=2); o.write("\n")
    render(files)


def verify():
    """Every generated point and source must still be word for word in the live article."""
    bad = 0
    for f, s in specs(Q).items():
        if "lang" not in s: continue  # the first five posts were written by hand
        a = article(s["article"])
        if s["type"] == "reel":
            wrong = [x[2:] for x in s["caption"].split("\n") if x.startswith("• ") and x[2:] not in a["page"]]
            if wrong: bad += 1; print(f"::error::{f}: not in the article: {wrong}")
            continue
        have = {t for t, _ in a["points"]}
        wrong = [x["body"] for x in s["slides"][1:-1] if x["body"] not in have] + [n for n in s["slides"][-1]["sources"] if n not in a["sources"]]
        n = len(s["slides"]) - 2
        if wrong or not 3 <= n <= 5: bad += 1; print(f"::error::{f}: {n} points; not in the article: {wrong}")
    print("All queued posts match their articles." if not bad else f"{bad} posts differ."); sys.exit(bool(bad))


def check():
    done = set()
    for u in urls():
        if ("hi" if "/hi/" in u else "en") in done: continue
        a = article(u)
        s = spec_for(a, {}, "_check")
        if s:
            with open("/tmp/_check.json", "w", encoding="utf-8") as o: json.dump(s, o, ensure_ascii=False)
            render(["/tmp/_check.json"]); done.add(a["lang"])
        if len(done) == 2: break
    subprocess.run(["rm", "-rf", "social/media/_check"]); print("Site and renderer OK:", sorted(done))
    if len(done) < 2: sys.exit(1)


if __name__ == "__main__":
    os.chdir(os.path.dirname(os.path.abspath(__file__)))
    a = sys.argv[1] if len(sys.argv) > 1 else "30"
    cmds = {"check": check, "verify": verify, "refresh": refresh}
    if a == "mix": mix()
    elif a == "reel": reel(*sys.argv[2:])
    else: cmds[a]() if a in cmds else fill(int(a))
