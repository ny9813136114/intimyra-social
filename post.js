// Posts the next Intimyra carousel or Reel from social/queue/<YYYY-MM-DD>-<id>.json to Instagram and the Facebook Page
// through Meta's Graph API. Slides are the PNGs committed in social/media/<id>/slide-N.png (public raw URLs; the
// repo is public); a Reel ("type": "reel") is social/media/<id>/reel.mp4 + cover.jpg. Based on parachar-social/ig.js (same duplicate checks).
// Usage: META_TOKEN=... node post.js due            print the queue file that is due now, or "none"
//        META_TOKEN=... node post.js post [file]     post that file (default: the one that is due)
// Rules: at most one post per IST day; the oldest unposted file whose date is today or earlier goes first.
// A file with "needs_owner" is skipped and the next one goes out in its place. Log: social/published/log.json (so nothing goes out twice).
// Secrets/vars (never in files): META_TOKEN (a Page access token for Intimyra), META_PAGE_ID, META_IG_ID.
const fs = require('fs'), path = require('path');

const G = 'https://graph.facebook.com/v21.0';
const token = process.env.META_TOKEN;
const repo = process.env.GITHUB_REPOSITORY || 'ny9813136114/intimyra-social';
const Q = 'social/queue', PUB = 'social/published', LOG = path.join(PUB, 'log.json');
const PAGE = process.env.META_PAGE_ID || '1566804419842189';  // Intimyra FB Page (Graph id)
const IG = process.env.META_IG_ID || '17841450575248935';      // @intimyra
const sleep = ms => new Promise(r => setTimeout(r, ms));
const istDate = () => new Date(Date.now() + 5.5 * 3600e3).toISOString().slice(0, 10);

async function graph(method, p, params = {}, tok = token) {
  const body = new URLSearchParams({ ...params, access_token: tok });
  const res = method === 'GET' ? await fetch(`${G}${p}?${body}`) : await fetch(G + p, { method, body });
  const j = await res.json().catch(() => ({}));
  if (!res.ok || j.error) throw new Error(`${method} ${p}: ${res.status} ${JSON.stringify(j.error || j).slice(0, 300)}`);
  return j;
}

async function publish(id) {
  for (let i = 0; i < 40; i++) {
    const { status_code: st, status } = await graph('GET', `/${id}`, { fields: 'status_code,status' });
    if (st === 'FINISHED') return (await graph('POST', `/${IG}/media_publish`, { creation_id: id })).id;
    if (st === 'ERROR' || st === 'EXPIRED') throw new Error(`Instagram could not process the media: ${status}`);
    await sleep(10e3);
  }
  throw new Error('Instagram processing took over 7 minutes');
}

// Meta sometimes answers media_publish with an error although the post went live. Before posting, and after a
// failed publish, look at the latest posts: one with the same caption start from the last 12 hours = already live.
async function alreadyLive(caption) {
  const head = caption.trim().slice(0, 120);
  const { data = [] } = await graph('GET', `/${IG}/media`, { fields: 'id,caption,timestamp', limit: '8' });
  const m = data.find(x => (x.caption || '').trim().slice(0, 120) === head && Date.now() - Date.parse(x.timestamp) < 12 * 3600e3);
  return m ? m.id : null;
}

async function igReel(video, cover, caption) {
  return publish((await graph('POST', `/${IG}/media`, { media_type: 'REELS', video_url: video, cover_url: cover, caption, share_to_feed: 'true' })).id);
}

async function igCarousel(urls, caption) {
  const children = [];
  for (const u of urls) children.push((await graph('POST', `/${IG}/media`, { image_url: u, is_carousel_item: 'true' })).id);
  for (const c of children) {
    for (let i = 0; i < 20; i++) {
      const { status_code: st } = await graph('GET', `/${c}`, { fields: 'status_code' });
      if (st === 'FINISHED') break;
      if (st === 'ERROR') throw new Error(`Instagram could not process slide ${c}`);
      await sleep(5e3);
    }
  }
  const { id } = await graph('POST', `/${IG}/media`, { media_type: 'CAROUSEL', children: children.join(','), caption });
  return publish(id);
}

// Works with a Page token (used as is) or a user token (exchanged for the Page's own token).
async function pageToken() {
  try { const r = await graph('GET', `/${PAGE}`, { fields: 'access_token' }); if (r.access_token) return r.access_token; } catch {}
  return token;
}

async function fbReel(video, text) {
  const pt = await pageToken();
  const { video_id } = await graph('POST', `/${PAGE}/video_reels`, { upload_phase: 'start' }, pt);
  const up = await fetch(`https://rupload.facebook.com/video-upload/v21.0/${video_id}`,
    { method: 'POST', headers: { Authorization: `OAuth ${pt}`, file_url: video } });
  if (!up.ok) throw new Error(`Facebook upload: ${up.status} ${(await up.text()).slice(0, 200)}`);
  await graph('POST', `/${PAGE}/video_reels`, { upload_phase: 'finish', video_id, video_state: 'PUBLISHED', description: text }, pt);
  return video_id;
}

async function fbPhotos(urls, text) {
  const pt = await pageToken();
  const media = [];
  for (const u of urls) media.push({ media_fbid: (await graph('POST', `/${PAGE}/photos`, { url: u, published: 'false' }, pt)).id });
  return (await graph('POST', `/${PAGE}/feed`, { message: text, attached_media: JSON.stringify(media) }, pt)).id;
}

function readLog() { return fs.existsSync(LOG) ? JSON.parse(fs.readFileSync(LOG, 'utf8')) : {}; }

function due() {
  const today = istDate();
  const log = readLog();
  if (Object.values(log).some(r => r.day === today && r.instagram)) return null; // one post per day
  if (!fs.existsSync(Q)) return null;
  const files = fs.readdirSync(Q).filter(n => /^\d{4}-\d{2}-\d{2}-.+\.json$/.test(n)).sort();
  let held = false;
  for (const f of files) {
    if (f.slice(0, 10) > today && !held) return null;
    const spec = JSON.parse(fs.readFileSync(path.join(Q, f), 'utf8'));
    if (!spec.needs_owner) return f;
    held = true; // a post waiting for the owner must not leave the day empty: the next one takes its place
  }
  return null;
}

(async () => {
  const [cmd, arg] = process.argv.slice(2);
  if (cmd === 'due') return console.log(due() || 'none');
  if (cmd !== 'post') throw new Error('usage: node post.js due|post [file]');
  const f = arg ? path.basename(arg) : due();
  if (!f) return console.log('Nothing due.');
  const spec = JSON.parse(fs.readFileSync(path.join(Q, f), 'utf8'));
  if (spec.needs_owner && process.env.DRY_RUN !== 'true') return console.log(`::warning::${f} needs the owner's input (${spec.needs_owner}); skipped.`);
  const dir = `social/media/${spec.id}`;
  const reel = spec.type === 'reel';
  const n = reel ? 0 : fs.readdirSync(dir).filter(x => /^slide-\d+\.png$/.test(x)).length;
  if (!reel && (n < 2 || n > 10)) throw new Error(`${dir}: a carousel needs 2-10 slides, found ${n}`);
  const names = reel ? ['reel.mp4', 'cover.jpg'] : Array.from({ length: n }, (_, i) => `slide-${i + 1}.png`);
  const urls = names.map(x => `https://raw.githubusercontent.com/${repo}/main/${dir}/${x}`);
  const caption = spec.caption.slice(0, 2200), fbText = (spec.fb_caption || spec.caption).slice(0, 5000);

  if (process.env.DRY_RUN === 'true') { // check token, accounts and that Meta can fetch every slide; post nothing
    if (!token) throw new Error('META_TOKEN not set');
    const ig = await graph('GET', `/${IG}`, { fields: 'username' });
    const pg = await graph('GET', `/${PAGE}`, { fields: 'name' });
    console.log(`Token OK: Instagram @${ig.username}, Facebook Page "${pg.name}"`);
    try { // the captions say "link in bio", so the bio must have the link
      const b = await graph('GET', `/${IG}`, { fields: 'website,followers_count,media_count' });
      console.log(`${b.website ? '' : '::warning::'}Bio link: ${b.website || 'NONE'} | followers ${b.followers_count} | posts ${b.media_count}`);
    } catch (e) { console.log(`Bio link not readable: ${e.message.slice(0, 120)}`); }
    try { const { data } = await graph('GET', '/debug_token', { input_token: token }); console.log(`Token scopes: ${(data.scopes || []).join(' ')} | valid ${data.is_valid} | expires ${data.expires_at ? new Date(data.expires_at * 1000).toISOString() : 'never'}`); }
    catch (e) { console.log(`Token scopes not readable: ${e.message.slice(0, 120)}`); }
    for (const u of urls) {
      const r = await fetch(u, { method: 'HEAD' });
      console.log(`${r.ok ? 'OK     ' : 'MISSING'} ${u}`);
      if (!r.ok) throw new Error(`file not reachable: ${u}`);
    }
    return console.log(`Dry run passed for ${f}; nothing was posted.`);
  }
  if (!token) throw new Error('META_TOKEN not set');

  const log = readLog();
  const rec = log[spec.id] || (log[spec.id] = { file: f });
  if (!rec.instagram) {
    const live = await alreadyLive(caption);
    if (live) { rec.instagram = live; console.log('::warning::Already on Instagram (an earlier run published it); not posting again.'); }
    else try { rec.instagram = reel ? await igReel(...urls, caption) : await igCarousel(urls, caption); }
    catch (e) {
      await sleep(30e3);
      const id = await alreadyLive(caption).catch(() => null);
      if (!id) throw e;
      rec.instagram = id; console.log(`::warning::Meta reported an error (${e.message.slice(0, 120)}) but the post is live.`);
    }
    try { rec.permalink = (await graph('GET', `/${rec.instagram}`, { fields: 'permalink' })).permalink; } catch {}
    rec.day = istDate(); rec.at = new Date().toISOString();
    console.log(`Instagram posted: ${rec.permalink || rec.instagram}`);
  }
  if (!rec.facebook && process.env.FB_COPY !== 'off') {
    try { rec.facebook = reel ? await fbReel(urls[0], fbText) : await fbPhotos(urls, fbText); console.log(`Facebook posted: ${rec.facebook}`); }
    catch (e) { console.log(`::warning::Facebook post failed: ${e.message}`); }
  }
  fs.mkdirSync(PUB, { recursive: true });
  fs.writeFileSync(LOG, JSON.stringify(log, null, 2) + '\n');
  fs.renameSync(path.join(Q, f), path.join(PUB, f));
})().catch(e => { console.error(`::error::${e.stack || e}`); process.exit(1); });
