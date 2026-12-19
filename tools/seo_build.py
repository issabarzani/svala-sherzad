#!/usr/bin/env python3
"""Build the search-engine layer of the Svala Sherzad site from content.json.

Writes, between markers in index.html:
  <!--SEO:HEAD-->…<!--/SEO:HEAD-->   title, description, canonical, hreflang, Open Graph, JSON-LD
  <!--SEO:BODY-->…<!--/SEO:BODY-->   plain crawlable text (replaced by the live site when JS runs)
and writes sitemap.xml + robots.txt.

Run again whenever content.json or SITE_URL changes:  python3 tools/seo_build.py
"""
import json, html, os, re, datetime

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE_URL = 'https://svala.krd'          # final domain; every absolute URL is built from this
C = json.load(open(os.path.join(ROOT, 'content.json'), encoding='utf-8'))
e = lambda s: html.escape(str(s or ''), quote=True)
U = lambda p: p if re.match(r'^https?://', p or '') else SITE_URL + '/' + (p or '').lstrip('./')

NAME_EN, NAME_KU, NAME_AR = 'Svala Sherzad', 'سڤاڵە شێرزاد', 'سفالا شيرزاد'
ALT_NAMES = [NAME_KU, NAME_AR, 'سڤالا شێرزاد', 'سڤالا شيرزاد', 'Svala Shirzad', 'Svala Sherzad Designer', 'svala_sherzad', 'svaladesign', 'Svala Designer Erbil']
ROLE_EN = 'Social Media Specialist, Graphic Designer & Videographer'
ct = C.get('contact', {})
same_as = [u for u in [ct.get('instagram'), ct.get('behance'), ct.get('linkedin'), ct.get('telegram'), ct.get('tiktok'), ct.get('facebook'), ct.get('youtube')] if u]
services_en = [s['title']['en'] for s in C.get('services', [])]
projects = [p for p in C.get('projects', []) if p.get('show', True)]
social = [s for s in C.get('social', []) if s.get('show', True)]
videos = [v for v in C.get('videos', []) if v.get('show', True)]
clients = C.get('clients', [])
bio_en = C['about']['bio1']['en'] + ' ' + C['about']['bio2']['en']

title = f"{NAME_EN} · {NAME_KU} — Social Media Specialist & Videographer in Erbil"
desc = (f"{NAME_EN} ({NAME_KU}) is a social media specialist, graphic designer and videographer in Erbil, Kurdistan. "
        f"Branding, social media design and commercial video for {', '.join(clients[:6])} and more.")
keywords = ', '.join([NAME_EN, NAME_KU, NAME_AR, 'Svala Sherzad designer', 'social media specialist Erbil', 'graphic designer Erbil',
                      'videographer Erbil', 'video editor Kurdistan', 'branding Erbil', 'دیزاینەری سۆشیال میدیا هەولێر', 'ڤیدیۆگرافەر هەولێر',
                      'مصممة سوشيال ميديا أربيل'] + clients)
addr = {'@type': 'PostalAddress', 'addressLocality': 'Erbil', 'addressRegion': 'Kurdistan Region', 'addressCountry': 'IQ'}
pid = SITE_URL + '/#svala'
graph = [
    {'@type': 'Person', '@id': pid, 'name': NAME_EN, 'alternateName': ALT_NAMES, 'givenName': 'Svala', 'familyName': 'Sherzad',
     'jobTitle': ['Social Media Specialist', 'Graphic Designer', 'Videographer', 'Video Editor'], 'description': bio_en,
     'url': SITE_URL + '/', 'image': U('media/logo.jpg'), 'sameAs': same_as, 'address': addr, 'homeLocation': {'@type': 'Place', 'name': 'Erbil, Kurdistan Region, Iraq'},
     'knowsLanguage': ['ckb', 'en', 'ar'], 'knowsAbout': services_en + ['Branding', 'Visual identity', 'Commercial video', 'Reels', 'Content creation']},
    {'@type': 'ProfessionalService', '@id': SITE_URL + '/#studio', 'name': f'{NAME_EN} — Social Media, Design & Video', 'alternateName': NAME_KU,
     'founder': {'@id': pid}, 'url': SITE_URL + '/', 'image': U('media/og.jpg'), 'logo': U('media/logo.jpg'),
     'telephone': '+' + re.sub(r'\D', '', ct.get('whatsapp', '')), 'address': addr, 'areaServed': ['Erbil', 'Kurdistan Region', 'Iraq'], 'sameAs': same_as,
     'hasOfferCatalog': {'@type': 'OfferCatalog', 'name': 'Services', 'itemListElement': [{'@type': 'Offer', 'itemOffered': {'@type': 'Service', 'name': s['title']['en'], 'description': s['text']['en']}} for s in C.get('services', [])]}},
    {'@type': 'WebSite', '@id': SITE_URL + '/#site', 'url': SITE_URL + '/', 'name': NAME_EN, 'alternateName': [NAME_KU, NAME_AR], 'inLanguage': ['ckb', 'en', 'ar'], 'publisher': {'@id': pid}},
    {'@type': 'ProfilePage', '@id': SITE_URL + '/#page', 'url': SITE_URL + '/', 'name': title, 'about': {'@id': pid}, 'mainEntity': {'@id': pid}, 'isPartOf': {'@id': SITE_URL + '/#site'}},
    {'@type': 'ItemList', 'name': f'Portfolio of {NAME_EN}', 'itemListElement':
        [{'@type': 'ListItem', 'position': i + 1, 'item': {'@type': 'CreativeWork', 'name': f"{p['title']} — {p['desc']['en']}", 'image': U(p['cover']), 'creator': {'@id': pid}}} for i, p in enumerate(projects)] +
        [{'@type': 'ListItem', 'position': len(projects) + i + 1, 'item': {'@type': 'CreativeWork', 'name': f"{s['brand']} — {s['desc']['en']}", 'image': U(s['images'][0]['src']) if s.get('images') else None, 'creator': {'@id': pid}}} for i, s in enumerate(social)]},
]
jsonld = json.dumps({'@context': 'https://schema.org', '@graph': graph}, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')

head = f'''<!--SEO:HEAD-->
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<meta name="keywords" content="{e(keywords)}">
<meta name="author" content="{NAME_EN}">
<meta name="robots" content="index,follow,max-image-preview:large,max-snippet:-1,max-video-preview:-1">
<link rel="canonical" href="{SITE_URL}/">
<link rel="alternate" hreflang="ckb" href="{SITE_URL}/">
<link rel="alternate" hreflang="ku" href="{SITE_URL}/">
<link rel="alternate" hreflang="en" href="{SITE_URL}/?lang=en">
<link rel="alternate" hreflang="ar" href="{SITE_URL}/?lang=ar">
<link rel="alternate" hreflang="x-default" href="{SITE_URL}/">
<meta property="og:type" content="profile">
<meta property="og:site_name" content="{NAME_EN}">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{SITE_URL}/">
<meta property="og:image" content="{U('media/og.jpg')}">
<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{NAME_EN} logo">
<meta property="og:locale" content="ckb_IQ"><meta property="og:locale:alternate" content="en_US"><meta property="og:locale:alternate" content="ar_IQ">
<meta property="profile:first_name" content="Svala"><meta property="profile:last_name" content="Sherzad">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{e(title)}"><meta name="twitter:description" content="{e(desc)}"><meta name="twitter:image" content="{U('media/og.jpg')}">
<meta name="geo.region" content="IQ-AR"><meta name="geo.placename" content="Erbil">
<script type="application/ld+json">{jsonld}</script>
<!--/SEO:HEAD-->'''

li = lambda items: ''.join(f'<li>{x}</li>' for x in items)
body = f'''<!--SEO:BODY-->
<article class="seo-static" lang="en">
<header><h1>{NAME_EN} <span lang="ckb" dir="rtl">{NAME_KU}</span> <span lang="ar" dir="rtl">{NAME_AR}</span></h1>
<p>{ROLE_EN} — Erbil, Kurdistan Region, Iraq.</p>
<p lang="ckb" dir="rtl">{e(C['brand']['role']['ku'])} — {e(C['brand']['city']['ku'])}. {e(C['brand']['lead']['ku'])}</p>
<p lang="ar" dir="rtl">{e(C['brand']['role']['ar'])} — {e(C['brand']['city']['ar'])}.</p></header>
<section><h2>About {NAME_EN}</h2><p>{e(bio_en)}</p><p lang="ckb" dir="rtl">{e(C['about']['bio1']['ku'])} {e(C['about']['bio2']['ku'])}</p></section>
<section><h2>Services</h2><ul>{li(f"<strong>{e(s['title']['en'])}</strong> — {e(s['text']['en'])} <span lang='ckb' dir='rtl'>({e(s['title']['ku'])})</span>" for s in C.get('services', []))}</ul></section>
<section><h2>Branding &amp; case studies by {NAME_EN}</h2><ul>{li(f"<a href='{e(p['full'])}'>{e(p['title'])}</a> — {e(p['desc']['en'])}" for p in projects)}</ul></section>
<section><h2>Social media design by {NAME_EN}</h2><ul>{li(f"{e(s['brand'])} — {e(s['desc']['en'])} ({len(s.get('images', []))} posts)" for s in social)}</ul></section>
<section><h2>Videography &amp; video editing by {NAME_EN}</h2><ul>{li(f"{e(c)} — {sum(1 for v in videos if v['client'] == c)} videos" for c in dict.fromkeys(v['client'] for v in videos))}</ul></section>
<section><h2>Brands {NAME_EN} has worked with</h2><p>{e(', '.join(clients))}</p></section>
<section><h2>Contact {NAME_EN}</h2><ul>
<li>WhatsApp: <a href="https://wa.me/{re.sub(r'[^0-9]', '', ct.get('whatsapp', ''))}">{e(ct.get('phone'))}</a></li>
{''.join(f"<li><a href='{e(u)}' rel='me'>{e(u)}</a></li>" for u in same_as)}
</ul></section>
</article>
<!--/SEO:BODY-->'''

p = os.path.join(ROOT, 'index.html')
s = open(p, encoding='utf-8').read()
s = re.sub(r'<!--SEO:HEAD-->.*?<!--/SEO:HEAD-->', lambda m: head, s, flags=re.S)
s = re.sub(r'<!--SEO:BODY-->.*?<!--/SEO:BODY-->', lambda m: body, s, flags=re.S)
open(p, 'w', encoding='utf-8').write(s)

today = datetime.date.today().isoformat()
alts = ''.join(f'<xhtml:link rel="alternate" hreflang="{h}" href="{u}"/>' for h, u in [('ckb', SITE_URL + '/'), ('en', SITE_URL + '/?lang=en'), ('ar', SITE_URL + '/?lang=ar'), ('x-default', SITE_URL + '/')])
imgs = ''.join(f'<image:image><image:loc>{e(U(x))}</image:loc></image:image>' for x in [pp['cover'] for pp in projects] + [im['src'] for ss in social for im in ss.get('images', [])][:900])
urls = ''.join(f'<url><loc>{e(u)}</loc><lastmod>{today}</lastmod>{alts}{imgs if u == SITE_URL + "/" else ""}</url>' for u in [SITE_URL + '/', SITE_URL + '/?lang=en', SITE_URL + '/?lang=ar'])
open(os.path.join(ROOT, 'sitemap.xml'), 'w', encoding='utf-8').write(
    f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml" xmlns:image="http://www.google.com/schemas/sitemap-image/1.1">{urls}</urlset>\n')
open(os.path.join(ROOT, 'robots.txt'), 'w').write(f'User-agent: *\nAllow: /\nDisallow: /admin/\n\nSitemap: {SITE_URL}/sitemap.xml\n')
print('SEO built for', SITE_URL, '| projects', len(projects), '| social', len(social), '| videos', len(videos))
