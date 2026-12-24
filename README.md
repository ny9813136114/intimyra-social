# intimyra-social

Intimyra ke Instagram (@intimyra) aur Facebook Page par roz 1 post (Reels zyada, carousel kam), GitHub Actions + Meta Graph API se.

## Kaise chalta hai
1. Har post ek JSON hai: `social/queue/<YYYY-MM-DD>-<id>.json` (caption, fb_caption, slides).
2. `/usr/bin/python3 render.py social/queue/<file>.json` (English + Hindi; fonts `fonts/` mein hain) slides banata hai: `social/media/<id>/slide-N.png` (1080x1350). PNGs commit hote hain (repo public hai, Meta raw URLs se image leta hai).
3. Workflow **Intimyra post** roz **19:30 IST** par (Shanivar 20:30; GitHub late ho to 22:30 tak) sabse purani due file post karta hai (din mein max 1), phir use `social/published/` mein move karta hai aur `social/published/log.json` mein likhta hai.

## Queue apne aap bharti hai
- Workflow **Intimyra queue** har Monday subah queue ko 30 posts tak bharta hai (EN aur HI baari-baari). Ye kuch post nahi karta aur isse META_TOKEN nahi milta.
- `fill.py` article ke "Key points" ke 3-5 bullets **shabd-ba-shabd** leta hai, aur sources article ki "Sources" list se. AI kuch nahi likhta.
- Bharne se pehle `fill.py refresh` queue ki posts ko live article se milakar taaza karta hai; `fill.py verify` har point check karta hai.
- Cover ki line: `social/covers.json` (sirf sawaal ya topic, koi claim nahi). Wahan na ho to article ka title.
- Jo article post nahi karna: `social/skip.json` mein slug + wajah. Wapas laana ho to line hata do.
- Ek hi topic ka EN aur HI post kam se kam 14 din door. Sab articles khatam hone par sabse purana 120 din baad dobara aata hai.

## Reels (cartoon video)
- Har Reel ka alag genre, kahani aur kirdaar: `reels/episodes.py` (dialogue + awaaz), `reels/scenes/<episode>.js` (animation), `reels/mix.py` (music). Facts sirf us article se jiska link Reel ki JSON mein hai.
- Aakhri 3 second mein "Follow @intimyra" + "बायो में लिंक" ke button `reels/cta.sh` lagata hai (`make.sh` khud chalata hai). Isliye Instagram bio mein intimyra.com ka link hona zaroori hai; dry run batata hai ki link hai ya nahi.
- Banana: `python voice.py <episode> && python mix.py <episode> && ./make.sh <episode> <reel-id> <cover second>` (`reels/` ke andar). Awaaz Kokoro v1.0 multi-lang model se (`KOKORO_DIR`; pip: onnxruntime misaki phonemizer-fork soundfile numpy; apt: espeak-ng ffmpeg; node: playwright). Ye GitHub par apne aap nahi banta.
- Queue mein daalna: `/usr/bin/python3 fill.py reel ...`, phir `fill.py mix` (Ravivar se Guruvar Reel, Shukra aur Shani carousel).
- Har nayi Reel mein `needs_owner` hota hai: owner video dekh le, phir JSON se wo line hata do. Tab tak uski jagah agli post jaati hai.
- Files: `social/media/<reel-id>/reel.mp4` + `cover.jpg`. Reels khatam ho jayein to roz carousel jaata hai.

## Setup (owner)
- Secret `META_TOKEN` = Intimyra **Page** access token (Graph API Explorer > extend > `me/accounts` > Intimyra ka `access_token`). Token kabhi file ya chat mein nahi.
- IDs default `post.js` mein hain (Page 1566804419842189, IG 17841450575248935); chahe to variables `META_PAGE_ID`, `META_IG_ID`.
- Pehle test: Actions > Intimyra post > Run workflow (dry run ON). Pass ho to dry run OFF karke ek baar chalao.
- Roz automatic: 23 Dec 2026 se ON (owner ki haan). Rokna ho to variable `AUTO_POST` = `off`. Facebook band: `FB_COPY` = `off`.

## Content rules
- Sirf education. Har fact Intimyra ke article se (jo khud NHS/CDC/FDA jaise sources par based hai); har post mein sources + "Education only, not medical advice".
- Koi nudity, explicit image, sexy hashtags ya clickbait nahi. "Medically reviewed" kabhi nahi likhna.
- Instagram caption mein link click nahi hota: "link in bio" + Google search line. Facebook caption mein UTM link.
- Ek file mein `"needs_owner": "<reason>"` ho to woh post skip hoti hai.
- Har caption mein: hook, article ke 2 points, ek sawaal, save line, link in bio, Google search line, sources, 5 hashtags (Instagram ki limit).

## YouTube Shorts
`python3 youtube.py` Reels ke title, description aur tags banata hai (`social/youtube/plan.json`). Video: bina button wali Reel par `CTA=cta-youtube reels/cta.sh`. Upload aur schedule YouTube Studio mein, sirf Intimyra ke apne channel par. Files branch `youtube-shorts` mein.
