"""YouTube Shorts plan: python3 youtube.py [folder] -> social/youtube/plan.json, and in the folder shorts.txt (what to paste in YouTube Studio).
Uploads are not done here: a new Google API project may only upload private videos until Google audits it, and vidIQ has room for one channel only.
So the Shorts are uploaded and scheduled once in YouTube Studio, on the INTIMYRA channel (branch "youtube-shorts" has the files).
Videos: the Reel without Instagram buttons + CTA=cta-youtube reels/cta.sh. Channel setting: "not made for kids"."""
import glob, json, re, sys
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
for i, x in enumerate(out, 1):
    x["day"] = max(x["day"], "2026-12-25"); x["file"] = f"{i:02d}-{x['id'][5:]}.mp4"
if len(sys.argv) > 1:
    with open(sys.argv[1] + "/shorts.txt", "w", encoding="utf8") as o:
        for i, x in enumerate(out, 1):
            o.write(f"########## SHORT {i:02d} ##########\nFILE: {x['file']}\nSCHEDULE: {x['day'][8:]}-{x['day'][5:7]}-{x['day'][:4]}, 19:00 (7:00 PM)\nTITLE:\n{x['title']}\n\nDESCRIPTION:\n{x['description']}\n\nTAGS:\n{', '.join(x['tags'])}\n\n\n")
json.dump(out, open("social/youtube/plan.json", "w", encoding="utf8"), ensure_ascii=False, indent=1)
print(len(out), "Shorts, longest title", max(len(x["title"]) for x in out))
