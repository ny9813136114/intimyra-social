"""YouTube Shorts plan: python3 youtube.py -> social/youtube/plan.json (title, description, tags, date per Reel).
Uploads are not done here: a new Google API project may only upload private videos until Google audits it,
so the Shorts are scheduled through vidIQ, after the owner's yes, on the owner's INTIMYRA channel only (never on another channel).
Videos: the Reel without Instagram buttons + CTA=cta-youtube reels/cta.sh. Channel setting: "not made for kids"."""
import glob, json, re
SUB = "🔔 ऐसी जानकारी रोज़ पाने के लिए चैनल को Subscribe करें।"
out = []
for f in sorted(glob.glob("social/queue/*.json") + glob.glob("social/published/*.json")):
    d = json.load(open(f, encoding="utf8"))
    if not isinstance(d, dict) or d.get("type") != "reel": continue
    p = d["caption"].split("\n\n"); lines = p[0].split("\n"); tags = re.findall(r"#(\w+)", d["caption"])
    keep = []
    for x in p:
        if "📌" in x: x = "\n".join(l for l in x.split("\n") if "📌" not in l and "Follow" not in l) + "\n" + SUB
        if "link in bio" in x: x = "📖 पूरी गाइड: " + d["article"] + "\n🔗 लिंक चैनल की प्रोफ़ाइल में भी है"
        if x.startswith("#"): x = "#shorts " + " ".join("#" + t for t in tags[:3])
        keep.append(x)
    t, desc = lines[0], "\n\n".join(keep)
    assert len(t) <= 100 and not re.search("[<>]", t + desc) and "Follow" not in desc and "bio" not in desc and desc.count("Subscribe") == 1, (f, len(t))
    out.append(dict(id=d["id"], day=f.split("/")[-1][:10], article=d["article"], title=t, description=desc, tags=tags + ["sexual health hindi", "intimyra"]))
out.sort(key=lambda x: x["day"])
json.dump(out, open("social/youtube/plan.json", "w", encoding="utf8"), ensure_ascii=False, indent=1)
print(len(out), "Shorts, longest title", max(len(x["title"]) for x in out))
