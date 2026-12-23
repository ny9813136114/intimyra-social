# intimyra-social

Intimyra ke Instagram (@intimyra) aur Facebook Page par roz 1 carousel post, GitHub Actions + Meta Graph API se.

## Kaise chalta hai
1. Har post ek JSON hai: `social/queue/<YYYY-MM-DD>-<id>.json` (caption, fb_caption, slides).
2. `/usr/bin/python3 render.py social/queue/<file>.json` (English + Hindi; fonts `fonts/` mein hain) slides banata hai: `social/media/<id>/slide-N.png` (1080x1350). PNGs commit hote hain (repo public hai, Meta raw URLs se image leta hai).
3. Workflow **Intimyra post** roz 18:30-22:30 IST ke beech sabse purani due file post karta hai (din mein max 1), phir use `social/published/` mein move karta hai aur `social/published/log.json` mein likhta hai.

## Queue apne aap bharti hai
- Workflow **Intimyra queue** har Monday subah queue ko 30 posts tak bharta hai (EN aur HI baari-baari). Ye kuch post nahi karta aur isse META_TOKEN nahi milta.
- `fill.py` article ke "Key points" ke 3-5 bullets **shabd-ba-shabd** leta hai, aur sources article ki "Sources" list se. AI kuch nahi likhta.
- Bharne se pehle `fill.py refresh` queue ki posts ko live article se milakar taaza karta hai; `fill.py verify` har point check karta hai.
- Cover ki line: `social/covers.json` (sirf sawaal ya topic, koi claim nahi). Wahan na ho to article ka title.
- Jo article post nahi karna: `social/skip.json` mein slug + wajah. Wapas laana ho to line hata do.
- Ek hi topic ka EN aur HI post kam se kam 14 din door. Sab articles khatam hone par sabse purana 120 din baad dobara aata hai.

## Setup (owner)
- Secret `META_TOKEN` = Intimyra **Page** access token (Graph API Explorer > extend > `me/accounts` > Intimyra ka `access_token`). Token kabhi file ya chat mein nahi.
- IDs default `post.js` mein hain (Page 1566804419842189, IG 17841450575248935); chahe to variables `META_PAGE_ID`, `META_IG_ID`.
- Pehle test: Actions > Intimyra post > Run workflow (dry run ON). Pass ho to dry run OFF karke ek baar chalao.
- Roz automatic: variable `AUTO_POST` = `on`. Rokna: `off`. Facebook band: `FB_COPY` = `off`.

## Content rules
- Sirf education. Har fact Intimyra ke article se (jo khud NHS/CDC/FDA jaise sources par based hai); har post mein sources + "Education only, not medical advice".
- Koi nudity, explicit image, sexy hashtags ya clickbait nahi. "Medically reviewed" kabhi nahi likhna.
- Instagram caption mein link click nahi hota: "link in bio" + Google search line. Facebook caption mein UTM link.
- Ek file mein `"needs_owner": "<reason>"` ho to woh post skip hoti hai.
