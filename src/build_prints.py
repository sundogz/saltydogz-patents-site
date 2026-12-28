#!/usr/bin/env python3
"""Makes one page per patent print (site/prints/<id>.html), the list of every print
(site/prints/index.html), the picture each page and pin uses (site/img/one/<id>.jpg),
sitemap.xml and robots.txt. Run after the print list (/home/claude/site_P.json) changes:

    python3 src/build_prints.py

The shop itself stays in src/page.html. These pages exist so Google and Pinterest can see
every print; each one sends shoppers into the shop window for that print (shop?p=<id>).
Rules: no Etsy star rating anywhere, no street address (Morehead City, NC is fine).
"""
import json, os, html, datetime
from PIL import Image
from feed import write, offer

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = os.path.join(ROOT, 'site')
SHOP = 'https://saltydogzpatents.com'
P = json.load(open(os.environ.get('PATENTS_JSON', '/home/claude/site_P.json')))
CK = ['black', 'blue', 'green', 'red', 'purple', 'vintage']
CN = {'black': 'Black', 'blue': 'Blueprint blue', 'green': 'Green', 'red': 'Red', 'purple': 'Purple', 'vintage': 'Vintage'}
LOW, HIGH = 25, 355  # 8x10 unframed .. 24x36 metal (keep in step with PRICE/FA/HA in src/page.html)
e = lambda s: html.escape(str(s or ''), quote=True)

# 1) one picture per print, in its lead color
os.makedirs(os.path.join(SITE, 'img', 'one'), exist_ok=True)
for p in P:
    out = os.path.join(SITE, 'img', 'one', p['id'] + '.jpg')
    src = os.path.join(SITE, 'img', 's', p['id'] + '.webp')
    if os.path.exists(out) and os.path.getmtime(out) >= os.path.getmtime(src):
        continue
    im = Image.open(src).convert('RGB'); tw = im.width // 6; i = CK.index(p.get('lead') or 'blue')
    im.crop((i * tw, 0, (i + 1) * tw, im.height)).save(out, quality=82, optimize=False, progressive=True)

CSS = """:root{--paper:#ece2cb;--paper2:#f5efe1;--ink:#1c1a15;--soft:#5d5546;--rule:#cfc2a3;--bp:#0f3a5c;--navy:#25245e;--seal:#8e2a22;
--serif:"Cormorant Garamond",Georgia,serif;--ui:Jost,system-ui,sans-serif;--type:"Special Elite","Courier New",monospace}
*{box-sizing:border-box}body{margin:0;background:var(--paper2);color:var(--ink);font:17px/1.6 var(--ui)}
a{color:inherit}h1,h2{font-family:var(--serif);font-weight:500;line-height:1.05;margin:0}
.ann{background:var(--bp);color:#e6eef5;text-align:center;font:14px/1 var(--ui);letter-spacing:.06em;padding:12px 16px}
.top{border-bottom:1px solid var(--rule);background:rgba(245,239,225,.92)}
.top div{max-width:1180px;margin:0 auto;padding:10px 24px;display:flex;align-items:center;justify-content:space-between;gap:16px}
.mark{display:flex;align-items:center;gap:12px;text-decoration:none;color:var(--navy)}.mark img{width:48px;height:auto}
.mark b{font:600 22px/1 var(--serif);letter-spacing:.12em}.top nav a{margin-left:18px;text-decoration:none;font-size:15px}
main{max-width:1180px;margin:0 auto;padding:28px 24px 64px}
.crumb{font:13px var(--type);color:var(--soft)}.crumb a{text-decoration:none}
.pr{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:48px;align-items:start;margin-top:18px}
.pic{background:#e9e3d8;padding:28px;box-shadow:0 18px 40px -24px rgba(40,30,20,.6)}.pic img{display:block;width:100%;height:auto;box-shadow:0 6px 18px -8px rgba(0,0,0,.5)}
h1{font-size:clamp(38px,5vw,60px)}.facts{font:14px/1.7 var(--type);color:var(--soft);margin:14px 0 18px}
.facts b{color:var(--ink);font-weight:400}.price{font:600 26px var(--serif);margin:18px 0 6px}
.cols{display:flex;gap:8px;margin:10px 0 4px}.cols span{width:22px;height:22px;border-radius:50%;border:1px solid rgba(0,0,0,.25)}
.btn{display:inline-block;background:var(--navy);color:#fff;text-decoration:none;padding:14px 26px;font-weight:500;margin-top:14px}
.btn:hover{background:var(--bp)}.small{font-size:14px;color:var(--soft)}
.more{margin-top:56px;border-top:1px solid var(--rule);padding-top:26px}.more h2{font-size:30px;margin-bottom:16px}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(150px,1fr));gap:20px}.grid a{text-decoration:none;font-size:15px}
.grid img{width:100%;height:auto;display:block;margin-bottom:6px;box-shadow:0 4px 12px -6px rgba(0,0,0,.5)}
.list h2{font-size:30px;margin:34px 0 10px}.list ul{columns:3 220px;padding:0;list-style:none;margin:0}.list li{margin:0 0 4px}
footer{border-top:1px solid var(--rule);text-align:center;padding:24px;font-size:14px;color:var(--soft)}
@media(max-width:760px){.pr{grid-template-columns:1fr;gap:24px}.top nav a{display:block;margin:0;padding:5px 0;text-align:right;white-space:nowrap;line-height:1.3}.mark b{font-size:17px}}"""
COLORS = {'black': '#1a1a1a', 'blue': '#1d4470', 'green': '#1f5a48', 'red': '#7a1e22', 'purple': '#4f2565', 'vintage': '#cdb98f'}

def shell(title, desc, canon, body, img='', ld=None):
    return f"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)}</title><meta name="description" content="{e(desc)}"><link rel="canonical" href="{canon}">
<meta property="og:type" content="{'product' if ld else 'website'}"><meta property="og:site_name" content="Salty Dogz Patent Co.">
<meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}"><meta property="og:url" content="{canon}">
{f'<meta property="og:image" content="{SHOP}{img}"><meta name="twitter:card" content="summary_large_image">' if img else ''}
{f'<meta property="product:price:amount" content="{LOW}.00"><meta property="product:price:currency" content="USD"><meta property="og:availability" content="instock">' if ld else ''}
<link rel="icon" href="/img/pete.png"><link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@500;600&family=Jost:wght@400;500&family=Special+Elite&display=swap" rel="stylesheet">
<style>{CSS}</style>{f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>' if ld else ''}<script src="/px.js"></script></head><body>
<div class="ann">Vintage patent prints, made to order. Free US shipping on orders of $35 or more.</div>
<header class="top"><div><a class="mark" href="/"><img src="/img/pete.png" alt="" width="122" height="118"><b>SALTY DOGZ PATENT CO.</b></a>
<nav><a href="/shop">Shop all prints</a><a href="/prints/">Every print</a></nav></div></header>
<main>{body}</main><footer>Salty Dogz Patent Co. · Morehead City, NC · Questions? <a href="mailto:dave@saltydogzmaps.com">dave@saltydogzmaps.com</a> · Also from us: <a href="https://saltydogzmaps.com">custom maps</a>, <a href="https://saltypour.com">cocktail prints</a> and <a href="https://saltydogzposters.com">space and zodiac art</a> · <a href="/returns">Returns</a> · <a href="/privacy">Privacy</a></footer></body></html>"""

by_cat = {}
for p in P: by_cat.setdefault(p['c'], []).append(p)
year = lambda p: (p.get('g') or p.get('f') or '')[-4:]
os.makedirs(os.path.join(SITE, 'prints'), exist_ok=True)
for p in P:
    canon = f"{SHOP}/prints/{p['id']}"; img = f"/img/one/{p['id']}.jpg"; yr = year(p)
    title = f"{p['t']} Patent Print ({yr}) | Salty Dogz Patent Co."
    desc = (p.get('d') or '')[:155].rsplit(' ', 1)[0] + '…' if len(p.get('d') or '') > 158 else p.get('d') or f"{p['t']} patent drawing print."
    facts = []
    if p.get('no'): facts.append(f"Patent No. <b>{e(p['no'])}</b>")
    if p.get('by'): facts.append(f"Inventor: <b>{e(p['by'])}</b>" + (f", {e(p['pl'])}" if p.get('pl') else ''))
    if p.get('f'): facts.append(f"Filed <b>{e(p['f'])}</b>")
    if p.get('g'): facts.append(f"Granted <b>{e(p['g'])}</b>")
    rel = [q for q in by_cat[p['c']] if q['id'] != p['id']]
    k = sum(map(ord, p['id'])) % max(1, len(rel)); rel = (rel[k:] + rel[:k])[:6]
    ld = {"@context": "https://schema.org", "@type": "Product", "name": f"{p['t']} Patent Print", "image": [SHOP + img],
          "description": p.get('d') or '', "sku": p['id'], "category": p['c'], "brand": {"@type": "Brand", "name": "Salty Dogz Patent Co."},
          "size": "8 x 10 in", "offers": offer(LOW, canon, 5.95)}
    body = f"""<div class="crumb"><a href="/prints/">Every print</a> › <a href="/prints/#{e(p['c'])}">{e(p['c'])}</a> › {e(p['t'])}</div>
<div class="pr"><div class="pic"><img src="{img}" alt="{e(p.get('alt') or p['t'] + ' patent drawing print')}" width="{764 if p.get('o')=='w' else 600}" height="{600 if p.get('o')=='w' else 764}"></div>
<div><h1>{e(p['t'])}</h1><div class="facts">{'<br>'.join(facts)}</div><p>{e(p.get('d'))}</p>
<div class="small">Comes in six colors:</div><div class="cols">{''.join(f'<span title="{CN[c]}" style="background:{COLORS[c]}"></span>' for c in CK)}</div>
<div class="price">From ${LOW}</div><div class="small">8×10 to 24×36. Unframed, framed (black, white or red oak), wood hanger or metal.</div>
<a class="btn" href="/shop?p={e(p['id'])}">Choose size and frame</a>
<p class="small">Matte, gallery-quality paper. Made to order and shipped from the US. Most orders arrive in 1 to 2 weeks. Free US shipping on orders of $35 or more.</p></div></div>
<section class="more"><h2>More {e(p['c'])} prints</h2><div class="grid">{''.join(f'<a href="/prints/{q["id"]}"><img src="/img/one/{q["id"]}.jpg" alt="" width="{764 if q.get('o')=='w' else 600}" height="{600 if q.get('o')=='w' else 764}" loading="lazy">{e(q["t"])}</a>' for q in rel)}</div></section>"""
    open(os.path.join(SITE, 'prints', p['id'] + '.html'), 'w').write(shell(title, desc, canon, body, img, ld))

# 2) every print, by category
cats = sorted(by_cat)
body = f"""<h1>Every patent print</h1><p class="small">{len(P):,} vintage U.S. patent drawings in {len(cats)} categories. Pick one to see it, or <a href="/shop">browse the shop</a>.</p>
<div class="list">""" + ''.join(f"""<h2 id="{e(c)}">{e(c)}</h2><ul>{''.join(f'<li><a href="/prints/{q["id"]}">{e(q["t"])}</a> <span class="small">({e(year(q))})</span></li>' for q in sorted(by_cat[c], key=lambda q: q['t']))}</ul>""" for c in cats) + "</div>"
open(os.path.join(SITE, 'prints', 'index.html'), 'w').write(shell(f"Every patent print ({len(P):,}) | Salty Dogz Patent Co.",
    f"All {len(P):,} vintage U.S. patent drawing prints from Salty Dogz Patent Co., sorted by category.", f"{SHOP}/prints/", body, '/img/sax-og.webp'))

# returns page (linked at the bottom of every page)
open(os.path.join(SITE, 'returns.html'), 'w').write(shell('Returns | Salty Dogz Patent Co.', 'Damaged or wrong prints are replaced free. How returns work at Salty Dogz Patent Co.', f'{SHOP}/returns',
    """<div style="max-width:680px"><h1>Returns</h1><p><b>Damaged or wrong print?</b> We’ll replace it free. Email a photo to <a href="mailto:dave@saltydogzmaps.com">dave@saltydogzmaps.com</a> within 21 days of delivery.</p>
<p><b>Other returns:</b> Every print is made to order, so we don’t take returns for other reasons. Not sure about a size or color? Write to us before you order.</p></div>"""))

# privacy page (linked at the bottom of every page)
open(os.path.join(SITE, 'privacy.html'), 'w').write(shell('Privacy | Salty Dogz Patent Co.', 'What Salty Dogz Patent Co. does with your information.', f'{SHOP}/privacy',
    """<div style="max-width:680px"><h1>Privacy</h1><p>We use your name, email and address to make and deliver your order. Stripe handles payment, and we never see your full card number. Printful prints and ships it, so they get your name and address.</p>
<p>This site also uses Meta’s pixel, which tells Facebook and Instagram about visits, carts and orders here so we can see if our ads work. If your browser sends a Global Privacy Control signal, we turn it off.</p>
<p>Questions? Write to <a href="mailto:dave@saltydogzmaps.com">dave@saltydogzmaps.com</a>.</p></div>"""))

# 3) sitemap + robots
today = datetime.date.today().isoformat()
urls = [f"{SHOP}/", f"{SHOP}/shop", f"{SHOP}/prints/"] + [f"{SHOP}/prints/{p['id']}" for p in P]
open(os.path.join(SITE, 'sitemap.xml'), 'w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    + ''.join(f'<url><loc>{u}</loc><lastmod>{today}</lastmod></url>\n' for u in urls) + '</urlset>\n')
open(os.path.join(SITE, 'robots.txt'), 'w').write(f"User-agent: *\nAllow: /\n\nSitemap: {SHOP}/sitemap.xml\n")
print('pages', len(P), 'sitemap urls', len(urls))

# 4) the product list for Google Shopping, Pinterest and Facebook
write(os.path.join(SITE, 'feed.xml'), 'Salty Dogz Patent Co.', SHOP + '/', [dict(id=p['id'], title=f"{p['t']} Patent Print, 8 x 10, Vintage {year(p)} Drawing Wall Art", description=p.get('d') or p['t'],
    link=f"{SHOP}/prints/{p['id']}", image=f"{SHOP}/img/one/{p['id']}.jpg", price=LOW, size='8 x 10', type='Patent Prints > ' + p['c']) for p in P], 5.95)
