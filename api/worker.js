// Svala Sherzad — content API (Cloudflare Worker)
// Bindings: KV namespace "CMS"; secret "ADMIN_PASSWORD".
// Routes:
//   GET  /api/content            public  — published site content (JSON) or 204
//   PUT  /api/content            admin   — publish new content (keeps 30 revisions)
//   GET  /api/revisions          admin   — list revisions
//   GET  /api/revisions/:id      admin   — read one revision
//   POST /api/login              public  — {password} -> {token}
//   GET  /api/media              admin   — list uploaded files
//   POST /api/media              admin   — upload a file (raw body, max 25 MB)
//   DELETE /api/media/:id        admin   — delete an uploaded file
//   GET  /m/:id                  public  — serve an uploaded file (supports Range)

const CORS = {
  'access-control-allow-origin': '*',
  'access-control-allow-methods': 'GET,POST,PUT,DELETE,OPTIONS',
  'access-control-allow-headers': 'authorization,content-type,x-filename',
  'access-control-expose-headers': 'content-length,content-range,accept-ranges',
  'access-control-max-age': '86400'
};
const json = (d, s = 200, h = {}) => new Response(JSON.stringify(d), { status: s, headers: { 'content-type': 'application/json; charset=utf-8', ...CORS, ...h } });
const enc = new TextEncoder();
const b64u = buf => btoa(String.fromCharCode(...new Uint8Array(buf))).replace(/\+/g, '-').replace(/\//g, '_').replace(/=+$/, '');
async function hmac(key, msg) {
  const k = await crypto.subtle.importKey('raw', enc.encode(key), { name: 'HMAC', hash: 'SHA-256' }, false, ['sign']);
  return b64u(await crypto.subtle.sign('HMAC', k, enc.encode(msg)));
}
function same(a, b) { if (a.length !== b.length) return false; let r = 0; for (let i = 0; i < a.length; i++) r |= a.charCodeAt(i) ^ b.charCodeAt(i); return r === 0; }
async function isAdmin(req, env) {
  if (!env.ADMIN_PASSWORD) return false;
  const t = (req.headers.get('authorization') || '').replace(/^Bearer\s+/i, '');
  const [exp, sig] = t.split('.');
  if (!exp || !sig || Date.now() > Number(exp)) return false;
  return same(sig, await hmac(env.ADMIN_PASSWORD, 'svala-admin:' + exp));
}
const newId = () => Date.now().toString(36) + Math.random().toString(36).slice(2, 8);

export default {
  async fetch(req, env) {
    const url = new URL(req.url);
    const p = url.pathname.replace(/\/+$/, '') || '/';
    if (req.method === 'OPTIONS') return new Response(null, { status: 204, headers: CORS });
    if (!env.CMS) return json({ error: 'KV binding CMS is missing' }, 500);

    try {
      // public: serve media
      if (req.method === 'GET' && p.startsWith('/m/')) {
        const id = p.slice(3);
        const { value, metadata } = await env.CMS.getWithMetadata('m:' + id, { type: 'arrayBuffer', cacheTtl: 3600 });
        if (!value) return new Response('Not found', { status: 404, headers: CORS });
        const size = value.byteLength;
        const base = { ...CORS, 'content-type': (metadata && metadata.type) || 'application/octet-stream', 'cache-control': 'public, max-age=31536000, immutable', 'accept-ranges': 'bytes' };
        const range = req.headers.get('range');
        const m = range && /bytes=(\d*)-(\d*)/.exec(range);
        if (m) {
          let start = m[1] === '' ? size - Number(m[2]) : Number(m[1]);
          let end = m[1] !== '' && m[2] !== '' ? Number(m[2]) : size - 1;
          start = Math.max(0, start); end = Math.min(size - 1, end);
          if (start > end) return new Response(null, { status: 416, headers: { ...base, 'content-range': `bytes */${size}` } });
          return new Response(value.slice(start, end + 1), { status: 206, headers: { ...base, 'content-range': `bytes ${start}-${end}/${size}`, 'content-length': String(end - start + 1) } });
        }
        return new Response(value, { headers: { ...base, 'content-length': String(size) } });
      }

      // public: content
      if (req.method === 'GET' && p === '/api/content') {
        const c = await env.CMS.get('content');
        if (!c) return new Response(null, { status: 204, headers: CORS });
        return new Response(c, { headers: { ...CORS, 'content-type': 'application/json; charset=utf-8', 'cache-control': 'no-cache' } });
      }

      // login
      if (req.method === 'POST' && p === '/api/login') {
        if (!env.ADMIN_PASSWORD) return json({ error: 'not-configured' }, 503);
        const body = await req.json().catch(() => ({}));
        const ok = same(await hmac('svala-pw', String(body.password || '')), await hmac('svala-pw', env.ADMIN_PASSWORD));
        if (!ok) { await new Promise(r => setTimeout(r, 900)); return json({ error: 'wrong-password' }, 401); }
        const exp = Date.now() + 12 * 3600 * 1000;
        return json({ token: exp + '.' + await hmac(env.ADMIN_PASSWORD, 'svala-admin:' + exp), expires: exp });
      }

      if (p === '/' || p === '/api') return json({ ok: true, service: 'svala-api' });

      // everything below needs a valid token
      if (!(await isAdmin(req, env))) return json({ error: 'unauthorized' }, 401);

      if (req.method === 'GET' && p === '/api/session') return json({ ok: true });

      if (req.method === 'PUT' && p === '/api/content') {
        const text = await req.text();
        if (text.length > 4_000_000) return json({ error: 'too-large' }, 413);
        let data; try { data = JSON.parse(text); } catch { return json({ error: 'invalid-json' }, 400); }
        const prev = await env.CMS.get('content');
        if (prev) await env.CMS.put('rev:' + (9e15 - Date.now()).toString().padStart(16, '0'), prev, { metadata: { ts: Date.now(), size: prev.length } });
        await env.CMS.put('content', JSON.stringify(data));
        const list = await env.CMS.list({ prefix: 'rev:' });
        for (const k of list.keys.slice(30)) await env.CMS.delete(k.name);
        return json({ ok: true, savedAt: Date.now() });
      }

      if (req.method === 'GET' && p === '/api/revisions') {
        const list = await env.CMS.list({ prefix: 'rev:' });
        return json(list.keys.map(k => ({ id: k.name.slice(4), ts: k.metadata && k.metadata.ts, size: k.metadata && k.metadata.size })));
      }
      if (req.method === 'GET' && p.startsWith('/api/revisions/')) {
        const c = await env.CMS.get('rev:' + p.split('/').pop());
        return c ? new Response(c, { headers: { ...CORS, 'content-type': 'application/json' } }) : json({ error: 'not-found' }, 404);
      }

      if (req.method === 'GET' && p === '/api/media') {
        const out = []; let cursor;
        do { const l = await env.CMS.list({ prefix: 'm:', cursor }); for (const k of l.keys) out.push({ id: k.name.slice(2), ...(k.metadata || {}) }); cursor = l.list_complete ? null : l.cursor; } while (cursor);
        return json(out.sort((a, b) => (b.ts || 0) - (a.ts || 0)));
      }
      if (req.method === 'POST' && p === '/api/media') {
        const buf = await req.arrayBuffer();
        if (buf.byteLength > 25 * 1024 * 1024) return json({ error: 'too-large', max: '25MB' }, 413);
        const id = newId();
        const meta = { type: req.headers.get('content-type') || 'application/octet-stream', name: decodeURIComponent(req.headers.get('x-filename') || id), size: buf.byteLength, ts: Date.now() };
        await env.CMS.put('m:' + id, buf, { metadata: meta });
        return json({ id, url: url.origin + '/m/' + id, ...meta });
      }
      if (req.method === 'DELETE' && p.startsWith('/api/media/')) {
        await env.CMS.delete('m:' + p.split('/').pop());
        return json({ ok: true });
      }
      return json({ error: 'not-found' }, 404);
    } catch (e) {
      return json({ error: 'server-error', detail: String(e && e.message || e) }, 500);
    }
  }
};
