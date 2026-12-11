# -*- coding: utf-8 -*-
"""Genereert statische HTML uit voorraad.csv: voorraad.html, heftruck/<slug>.html en sitemap.xml.
Draait automatisch in de GitHub Action na elke sheet-sync. Doel: voorraad leesbaar voor zoek- en AI-crawlers."""
import csv, io, json, os, re, html, glob, datetime, unicodedata
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
BASE = 'https://b-spaansen.nl'
TODAY = datetime.date.today().isoformat()
e = html.escape
WA = 'https://wa.me/31629061612?text='

def num(v):
    d = re.sub(r'\D', '', str(v or '')); return int(d) if d else 0
def fmt(n): return f'{int(round(n)):,}'.replace(',', '.')
def slugify(s):
    s = unicodedata.normalize('NFKD', s).encode('ascii', 'ignore').decode().lower()
    return re.sub(r'[^a-z0-9]+', '-', s).strip('-')

fotomap = json.load(open(os.path.join(ROOT, 'fotos.json'), encoding='utf-8')) if os.path.exists(os.path.join(ROOT, 'fotos.json')) else {}
lokaal = json.load(open(os.path.join(ROOT, 'fotos-lokaal.json'), encoding='utf-8')) if os.path.exists(os.path.join(ROOT, 'fotos-lokaal.json')) else {}
def photo(u):
    u = (u or '').strip()
    if not u: return ''
    _m = re.search(r'drive\.google\.com/file/d/([\w-]+)', u)
    if _m and _m.group(1) in lokaal: return 'https://b-spaansen.nl/' + lokaal[_m.group(1)]
    if u in fotomap: return f'https://lh3.googleusercontent.com/d/{fotomap[u]}=w1200'
    m = re.search(r'drive\.google\.com/file/d/([\w-]+)', u) or re.search(r'drive\.google\.com/(?:open|uc|thumbnail)\?[^#]*id=([\w-]+)', u)
    if m: return f'https://lh3.googleusercontent.com/d/{m.group(1)}=w1200'
    return u if re.match(r'https?://', u) else ''

VERKOCHT_EXTRA = ['toyota tonero 25 2015']

def load():
    text = open(os.path.join(ROOT, 'voorraad.csv'), encoding='utf-8').read()
    rows = [r for r in csv.reader(io.StringIO(text)) if any(c.strip() for c in r)]
    head = [h.strip().lower() for h in rows[0]]
    out, used = [], set()
    for r in rows[1:]:
        g = lambda n: (r[head.index(n)].strip() if n in head and head.index(n) < len(r) else '')
        merk, typ = g('merk'), g('type')
        if not merk or not typ or re.fullmatch(r'[-–—\s]*', merk) or re.fullmatch(r'[-–—\s]*', typ): continue
        status = g('status').lower()
        if f"{merk} {typ} {g('bouwjaar')}".lower() in VERKOCHT_EXTRA: status = 'verkocht'
        b = g('brandstof').lower()
        brand = 'Diesel' if 'diesel' in b else ('Gas (LPG)' if re.search(r'gas|lpg', b) else ('Elektrisch' if re.search(r'elek|electr|accu', b) else ''))
        hr = (g('hefvermogen (kg)') or g('hefvermogen')).lower()
        if 'ton' in hr:
            try: hef = round(float(re.sub(r'[^\d.]', '', hr.replace(',', '.'))) * 1000)
            except ValueError: hef = 0
        else: hef = num(hr)
        year = num(g('bouwjaar'))
        fotos_ = [p for p in (photo(g(f'foto {k}')) for k in range(1, 9)) if p]
        if not (fotos_ or num(g('prijs')) or hef): continue  # geen bruikbare gegevens: geen eigen pagina
        slug = slugify(f'{merk} {typ} {year or ""}')
        base, n = slug, 2
        while slug in used: slug = f'{base}-{n}'; n += 1
        used.add(slug)
        out.append(dict(slug=slug, merk=merk, type=typ, year=year, hef=hef, uren=num(g('draaiuren')), prijs=num(g('prijs')),
                        brand=brand, status=status if status in ('gereserveerd', 'verkocht') else 'beschikbaar',
                        mast=g('mast'), conditie=g('conditie'), besch=g('beschrijving'),
                        fotos=[p for p in (photo(g(f'foto {k}')) for k in range(1, 9)) if p]))
    return out

CSS = """:root{--navy:#0a1628;--accent:#f59e0b;--gray:#f4f6f9;--mut:#475569}
*{margin:0;padding:0;box-sizing:border-box}html{scroll-padding-top:84px}
body{font-family:'Barlow',sans-serif;color:#0f172a;background:#fff;line-height:1.65}
header{position:sticky;top:0;z-index:20;background:#eef1f6;border-bottom:3px solid var(--accent)}
.bar{max-width:1100px;margin:auto;padding:8px 20px;display:flex;align-items:center;justify-content:space-between;gap:12px}
.bar img{height:44px;width:auto;display:block}
.bar nav{display:flex;gap:22px;align-items:center;font-family:'Barlow Condensed',sans-serif;font-weight:600;letter-spacing:.04em;text-transform:uppercase}
.bar nav a{color:var(--navy);text-decoration:none}.tel{background:var(--accent);padding:8px 14px;border-radius:6px}
.wrap{max-width:1100px;margin:auto;padding:0 20px}
.hero{background:var(--navy);color:#fff;padding:40px 0 34px}
.crumbs{font-size:14px;color:#94a3b8;margin-bottom:12px}.crumbs a{color:#94a3b8}
h1{font-family:'Barlow Condensed',sans-serif;font-weight:800;font-size:clamp(30px,5.5vw,48px);line-height:1.08}
h1 em{font-style:normal;color:var(--accent)}
.sub{color:#cbd5e1;margin-top:8px;font-size:17px}
main{padding:30px 0 60px}
.gal{display:grid;grid-template-columns:repeat(auto-fill,minmax(240px,1fr));gap:10px;margin-bottom:26px}
.sold{position:relative}.sold-sticker{position:absolute;top:50%;left:50%;transform:translate(-50%,-50%) rotate(-18deg);background:#f97316;color:#fff;font-weight:900;font-size:clamp(22px,6vw,42px);letter-spacing:.14em;text-transform:uppercase;padding:8px 46px;border:3px solid #fff;box-shadow:0 6px 22px rgba(0,0,0,.35);white-space:nowrap;pointer-events:none;border-radius:4px;z-index:3}.gal .sold{aspect-ratio:16/10;max-height:560px}.card .sold{aspect-ratio:16/10}.gal img{width:100%;aspect-ratio:4/3;object-fit:cover;border-radius:10px;background:#e2e8f0}
.gal img:first-child{grid-column:1/-1;aspect-ratio:16/10;max-height:560px}
.price{font-family:'Barlow Condensed',sans-serif;font-weight:800;font-size:40px;color:var(--accent);line-height:1}
.price small{display:block;font-family:'Barlow',sans-serif;font-weight:400;font-size:14px;color:var(--mut);margin-top:6px}
table{border-collapse:collapse;width:100%;max-width:560px;margin:20px 0}
td,th{text-align:left;padding:10px 12px;border-bottom:1px solid #e2e8f0}th{width:45%;color:var(--mut);font-weight:500}
.desc p{margin-bottom:12px;max-width:760px}
.btns{display:flex;gap:10px;flex-wrap:wrap;margin:22px 0}
.btn{display:inline-flex;align-items:center;justify-content:center;background:var(--accent);color:var(--navy);font-family:'Barlow Condensed',sans-serif;font-weight:700;letter-spacing:.04em;text-transform:uppercase;text-decoration:none;padding:12px 20px;border-radius:8px;font-size:16px}
.btn.wa{background:#25d366;color:#fff}
.badge{display:inline-block;background:var(--accent);color:var(--navy);font-weight:600;font-size:13px;letter-spacing:.06em;text-transform:uppercase;padding:4px 10px;border-radius:4px;margin-bottom:10px}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:18px;margin-top:22px}
.card{display:block;border:1px solid #e2e8f0;border-radius:12px;overflow:hidden;text-decoration:none;color:inherit}
.card img{width:100%;aspect-ratio:16/10;object-fit:cover;background:#e2e8f0;display:block}
.card div{padding:14px 16px}.card h2{font-size:20px;color:var(--navy);margin-bottom:4px}.card p{color:var(--mut);font-size:15px}
.card .p{font-weight:700;color:var(--navy);margin-top:6px}
footer{background:var(--navy);color:#cbd5e1;padding:36px 0;font-size:15px}footer a{color:var(--accent);text-decoration:none}
@media(max-width:700px){.gal{grid-template-columns:1fr 1fr;gap:8px}.hero{padding:30px 0 26px}.bar nav a:not(.tel){display:none}.bar img{height:36px}.price{font-size:34px}.btn{flex:1}}"""

TRUCK_CSS = """
header{display:none}body{background:#fff}
.topbar{background:var(--navy);display:flex;justify-content:space-between;align-items:center;padding:14px 24px}
.back{color:#fff;text-decoration:none;font-family:'Barlow Condensed',sans-serif;font-weight:700;letter-spacing:.06em;text-transform:uppercase;font-size:14px;border:1px solid rgba(255,255,255,.25);border-radius:6px;padding:9px 14px;background:rgba(255,255,255,.06)}
.tlogo{height:44px;width:auto;display:block;background:#fff;border-radius:8px;padding:4px 10px}
.pwrap{max-width:1200px;margin:0 auto;padding:36px 24px 90px}
.pgrid{display:grid;grid-template-columns:1.1fr .9fr;gap:48px;align-items:start}
.pgmain{position:relative;aspect-ratio:4/3;background:#e9edf3;border-radius:10px;overflow:hidden;cursor:zoom-in;display:flex;align-items:center;justify-content:center}
.pgm{width:100%;height:100%;object-fit:contain;display:block}.pgm[hidden]{display:none}
.pglogo{position:absolute;left:12px;bottom:12px;height:30px;background:#fff;padding:3px 8px;border-radius:6px;pointer-events:none}
.nv{position:absolute;top:50%;transform:translateY(-50%);z-index:3;width:46px;height:46px;border-radius:50%;border:0;background:rgba(255,255,255,.94);color:var(--navy);font-size:32px;line-height:1;font-weight:700;cursor:pointer;display:flex;align-items:center;justify-content:center;padding:0 0 4px;box-shadow:0 2px 10px rgba(0,0,0,.25)}
.nv.prev{left:12px}.nv.next{right:12px}
.cnt{position:absolute;right:12px;bottom:12px;background:rgba(10,22,40,.85);color:#fff;font-size:13px;font-weight:600;padding:4px 11px;border-radius:12px}
.chip{position:absolute;top:12px;right:12px;background:var(--accent);color:var(--navy);font-family:'Barlow Condensed',sans-serif;font-weight:800;font-size:20px;padding:5px 14px;border-radius:4px;z-index:2}
.pgmain .sold-sticker{z-index:2}
.ths{display:grid;grid-template-columns:repeat(4,1fr);gap:10px;margin-top:10px}
.th{border:2px solid transparent;border-radius:6px;overflow:hidden;background:#e9edf3;aspect-ratio:4/3;padding:0;cursor:pointer}.th.on{border-color:var(--accent)}
.th img{width:100%;height:100%;object-fit:contain;display:block}
.crumbs2{font-size:13px;color:#94a3b8;margin-bottom:10px}.crumbs2 a{color:#94a3b8}
.ptitle{font-family:'Barlow',sans-serif;font-weight:800;font-size:clamp(30px,4.4vw,46px);line-height:1.08;color:var(--navy);letter-spacing:-.01em}
.pmeta{color:var(--mut);margin:8px 0 14px;font-size:17px}
.pinfo .price{font-size:46px}
.icard{background:var(--gray);border-radius:12px;padding:22px;margin:22px 0 28px}
.icard h2{font-size:21px;color:var(--navy)}.icard p{color:var(--mut);font-size:15px;margin:4px 0 14px}
.ctas{display:flex;gap:10px;flex-wrap:wrap}
.cta{flex:1 1 200px;display:flex;align-items:center;justify-content:center;gap:8px;text-align:center;text-decoration:none;font-family:'Barlow Condensed',sans-serif;font-weight:700;letter-spacing:.04em;text-transform:uppercase;font-size:16px;padding:15px 16px;border-radius:8px;color:#fff}
.cta.wa{background:#25d366}.cta.tel{background:var(--navy)}.cta.ghost{background:var(--accent);color:var(--navy);flex-basis:100%}
.sh{font-size:22px;color:var(--navy);margin:26px 0 10px}
.pinfo table{max-width:none;margin:0 0 6px;border-radius:10px;overflow:hidden}
.pinfo tr:nth-child(odd){background:var(--gray)}.pinfo td,.pinfo th{border:0;padding:11px 14px}
.more{margin-top:24px;color:var(--mut);font-size:15px}
.mbar{display:none}
#lb{position:fixed;inset:0;z-index:6000;background:rgba(4,9,18,.97);display:none;align-items:center;justify-content:center}#lb.open{display:flex}
#lbimg{max-width:100vw;max-height:100vh;object-fit:contain}
#lb .nv{width:54px;height:54px}#lb .nv.prev{left:14px}#lb .nv.next{right:14px}
.lbback{position:absolute;top:14px;left:14px;z-index:3;background:var(--accent);color:var(--navy);border:0;border-radius:999px;padding:11px 18px;font-family:'Barlow Condensed',sans-serif;font-weight:800;font-size:16px;letter-spacing:.04em;text-transform:uppercase;cursor:pointer}
#lb .cnt{right:auto;left:50%;transform:translateX(-50%);bottom:16px}.lblogo{position:absolute;left:14px;bottom:14px;height:30px;background:#fff;padding:4px 8px;border-radius:6px}
@media(max-width:900px){.pgrid{grid-template-columns:1fr;gap:24px}.pwrap{padding:20px 16px 100px}.topbar{padding:10px 14px}.tlogo{height:34px}.back{font-size:12px;padding:8px 11px}
.mbar{display:flex;position:fixed;left:0;right:0;bottom:0;z-index:50;border-top:2px solid var(--navy)}.mbar a{flex:1;text-align:center;padding:15px 8px;font-family:'Barlow Condensed',sans-serif;font-weight:800;letter-spacing:.05em;text-transform:uppercase;text-decoration:none;font-size:17px}
.m1{background:var(--accent);color:var(--navy)}.m2{background:#25d366;color:#fff}.pinfo .price{font-size:38px}.nv{width:40px;height:40px;font-size:28px}.ths{gap:6px}#lb .nv{width:44px;height:44px;font-size:30px}.lbback{font-size:14px;padding:10px 15px}}
"""

LANDING = ['gebruikte-heftruck-kopen', 'heftruck-verkopen-inruilen', 'heftruck-huren', 'heftruckdealer-noord-holland', 'heftruck-kopen-gids']

def shell(title, desc, canonical, ld, body, og_img=None, extra_css=''):
    return f'''<!DOCTYPE html>
<html lang="nl">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<meta name="robots" content="index, follow, max-image-preview:large">
<meta name="theme-color" content="#0a1628">
<link rel="canonical" href="{canonical}">
<link rel="icon" href="/favicon.ico" sizes="any">
<link rel="icon" type="image/png" sizes="48x48" href="/favicon-48.png">
<link rel="icon" type="image/png" sizes="192x192" href="/favicon-192.png">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<meta property="og:type" content="website"><meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}"><meta property="og:url" content="{canonical}">
<meta property="og:locale" content="nl_NL"><meta property="og:site_name" content="B-Spaansen Heftrucks">
<meta property="og:image" content="{og_img or BASE + '/logo.png'}">
<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>
<link href="https://fonts.googleapis.com/css2?family=Barlow+Condensed:wght@600;800&family=Barlow:wght@400;500;600&display=swap" rel="stylesheet">
<style>{CSS}{extra_css}</style>
</head>
<body>
<header><div class="bar"><a href="/"><img src="/logo.png" alt="B-Spaansen Heftrucks"></a>
<nav><a href="/voorraad.html">Voorraad</a><a href="/bezoek-onze-locatie.html">Showroom</a><a href="/faq.html">Kennisbank</a><a class="tel" href="tel:+31629061612">+31 6 29061612</a></nav></div></header>
{body}
<footer><div class="wrap"><strong style="color:#fff">B-Spaansen In- en Verkoop Heftrucks</strong><br>
Schelphorst 22, A1 · 1771 SL Wieringerwerf<br>
<a href="tel:+31629061612">+31 6 29061612</a> · <a href="mailto:Barryspaansen@gmail.com">Barryspaansen@gmail.com</a><br>
Open donderdag t/m zondag, 08:00 – 19:00<br><br>
<a href="/">Home</a> · <a href="/voorraad.html">Voorraad</a> · <a href="/faq.html">Kennisbank</a> · <a href="/bezoek-onze-locatie.html">Showroom</a><br><a href="/heftruck-kopen-gids.html">Koopgids</a> · <a href="/gebruikte-heftruck-kopen.html">Heftruck kopen</a> · <a href="/heftruck-verkopen-inruilen.html">Verkopen of inruilen</a> · <a href="/heftruck-huren.html">Heftruck huren</a> · <a href="/heftruckdealer-noord-holland.html">Dealer Noord-Holland</a></div></footer>
</body></html>'''

SELLER = {"@type": "AutoDealer", "name": "B-Spaansen In- en Verkoop Heftrucks", "url": BASE + "/", "telephone": "+31629061612",
          "address": {"@type": "PostalAddress", "streetAddress": "Schelphorst 22, A1", "postalCode": "1771 SL", "addressLocality": "Wieringerwerf", "addressCountry": "NL"}}

def kind(t): return 'heftruck' if t['hef'] else 'machine'
def title_of(t):
    return f"{t['merk']} {t['type']}" + (f" ({t['year']})" if t['year'] else '')

def truck_page(t):
    name = title_of(t)
    specs = [('Merk', t['merk']), ('Type', t['type'])]
    if t['year']: specs.append(('Bouwjaar', str(t['year'])))
    if t['uren']: specs.append(('Draaiuren', fmt(t['uren'])))
    if t['hef']: specs.append(('Hefvermogen', f"{fmt(t['hef'])} kg"))
    if t['brand']: specs.append(('Brandstof / aandrijving', t['brand']))
    if t['mast']: specs.append(('Mast', t['mast']))
    if t['conditie']: specs.append(('Conditie', t['conditie']))
    specs.append(('Status', {'gereserveerd': 'Gereserveerd', 'verkocht': 'Verkocht'}.get(t['status'], 'Beschikbaar')))
    desc = f"Gebruikte {name}" if t['hef'] else f"{name}"; desc = desc + (f", {fmt(t['hef'])} kg hefvermogen" if t['hef'] else '') + (f", {t['brand'].lower()}" if t['brand'] else '') + \
           (f", {fmt(t['uren'])} draaiuren" if t['uren'] else '') + (f", € {fmt(t['prijs'])} excl. btw" if t['prijs'] else '') + \
           ". Te koop bij B-Spaansen in Wieringerwerf, bezichtigen op afspraak."
    ld = {"@context": "https://schema.org", "@type": "Product", "name": (f"{name} heftruck" if t['hef'] else name), "description": desc,
          "brand": {"@type": "Brand", "name": t['merk']}, "model": t['type'], "category": "Heftruck" if t['hef'] else "Overig",
          "itemCondition": "https://schema.org/UsedCondition", "url": f"{BASE}/heftruck/{t['slug']}.html",
          "additionalProperty": [{"@type": "PropertyValue", "name": k, "value": v} for k, v in specs if k not in ('Merk', 'Type')]}
    if t['fotos']: ld["image"] = t['fotos']
    offer = {"@type": "Offer", "priceCurrency": "EUR", "seller": SELLER,
             "availability": {"gereserveerd": "https://schema.org/LimitedAvailability", "verkocht": "https://schema.org/SoldOut"}.get(t['status'], "https://schema.org/InStock"),
             "url": f"{BASE}/heftruck/{t['slug']}.html", "itemCondition": "https://schema.org/UsedCondition"}
    if t['prijs']:
        offer["price"] = str(t['prijs']); offer["valueAddedTaxIncluded"] = False
    ld["offers"] = offer
    if not t['prijs']:
        # Prijs op aanvraag: wel productgegevens, geen Offer (er is geen prijs om te noemen).
        ld.pop("offers", None)
    crumbs = {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Home", "item": BASE + "/"},
        {"@type": "ListItem", "position": 2, "name": "Voorraad", "item": BASE + "/voorraad.html"},
        {"@type": "ListItem", "position": 3, "name": name, "item": f"{BASE}/heftruck/{t['slug']}.html"}]}
    gal = ''.join(f'<img src="{e(p)}" alt="{e(name)}{' heftruck' if t['hef'] else ''}, foto {i}" loading="{"eager" if i == 1 else "lazy"}">' for i, p in enumerate(t['fotos'], 1))
    if t['status'] == 'verkocht' and t['fotos']:
        i0 = gal.index('>') + 1
        gal = '<div class="sold" style="grid-column:1/-1">' + gal[:i0] + '<span class="sold-sticker">Verkocht</span></div>' + gal[i0:]
    paras = ''.join(f'<p>{e(x.strip())}</p>' for x in re.split(r'\n\s*\n|\n', t['besch']) if x.strip())
    price = ('<div class="price" style="font-size:28px;color:#f97316">Verkocht – helaas niet meer beschikbaar</div>' if t['status'] == 'verkocht' else f'<div class="price">€ {fmt(t["prijs"])}<small>Prijs excl. btw · vrijblijvend bezichtigen op afspraak</small></div>'
             if t['prijs'] else '<div class="price" style="font-size:28px">Prijs op aanvraag</div>')
    msg = f"Hallo, ik heb interesse in de {name} (zie b-spaansen.nl/heftruck/{t['slug']}.html)."
    from urllib.parse import quote
    fot = t['fotos']
    alt = lambda i: f"{name}{' heftruck' if t['hef'] else ''}, foto {i}"
    main = ''.join(f'<img class="pgm" src="{e(p)}" alt="{e(alt(i))}" data-i="{i-1}" loading="{"eager" if i == 1 else "lazy"}"{"" if i == 1 else " hidden"}>' for i, p in enumerate(fot, 1))
    thumbs = ''.join(f'<button type="button" class="th{" on" if i == 1 else ""}" data-i="{i-1}" aria-label="Foto {i}"><img src="{e(p)}" alt="{e(alt(i))}" loading="lazy"></button>' for i, p in enumerate(fot, 1))
    sticker = '<span class="sold-sticker">Verkocht</span>' if t['status'] == 'verkocht' else ''
    chip = '<span class="chip">Verkocht</span>' if t['status'] == 'verkocht' else ('<span class="chip">Gereserveerd</span>' if t['status'] == 'gereserveerd' else '')
    nav = '<button type="button" class="nv prev" aria-label="Vorige foto">‹</button><button type="button" class="nv next" aria-label="Volgende foto">›</button><span class="cnt"></span>' if len(fot) > 1 else ''
    gallery = (f'<div class="pgwrap"><div class="pgmain" id="pgmain">{main}{sticker}{chip}{nav}<img class="pglogo" src="/logo.png" alt="B-Spaansen"></div>'
               + (f'<div class="ths">{thumbs}</div>' if len(fot) > 1 else '') + '</div>') if fot else ''
    meta = ' · '.join(x for x in [f"Bouwjaar {t['year']}" if t['year'] else '', t['brand'], f"{fmt(t['hef'])} kg" if t['hef'] else '', f"{fmt(t['uren'])} uur" if t['uren'] else ''] if x)
    wa_btn = f'<a class="cta wa" href="{WA}{quote(msg)}" target="_blank" rel="noopener">💬 WhatsApp naar beschikbaarheid</a>'
    tel_btn = '<a class="cta tel" href="tel:+31629061612">📞 +31 6 29061612</a>'
    body = f'''<div class="topbar"><a class="back" href="/voorraad.html">← Terug naar voorraad</a><a href="/"><img class="tlogo" src="/logo.png" alt="B-Spaansen Heftrucks"></a></div>
<main class="pwrap"><div class="pgrid">
{gallery}
<div class="pinfo">
<div class="crumbs2"><a href="/">Home</a> › <a href="/voorraad.html">Voorraad</a> › {e(name)}</div>
<h1 class="ptitle">{e(t['merk'])} {e(t['type'])}{' ' + str(t['year']) if t['year'] else ''}</h1>
<p class="pmeta">{e(meta)}</p>
{price}
<div class="icard"><h2>Interesse in deze {kind(t)}?</h2><p>Neem direct contact op — wij reageren snel en persoonlijk.</p><div class="ctas">{wa_btn}{tel_btn}<a class="cta ghost" href="/#contact">Plan een bezichtiging</a></div></div>
<h2 class="sh">Beschrijving</h2><div class="desc">{paras}</div>
<h2 class="sh">Specificaties</h2><table>{''.join(f'<tr><th>{e(k)}</th><td>{e(v)}</td></tr>' for k, v in specs)}</table>
<p class="more">Zoek je iets anders? Bekijk de <a href="/voorraad.html">complete voorraad</a> of lees de <a href="/faq.html">kennisbank</a>. Transport door heel Nederland is bespreekbaar. Heftruck inruilen? <a href="/heftruck-verkopen-inruilen.html">Lees hoe het werkt</a>.</p>
</div></div></main>
<div class="mbar"><a class="m1" href="tel:+31629061612">📞 Bel</a><a class="m2" href="{WA}{quote(msg)}" target="_blank" rel="noopener">💬 WhatsApp</a></div>
<div id="lb" role="dialog" aria-modal="true" aria-label="Foto vergroten"><button type="button" class="lbback">← Terug naar advertentie</button><button type="button" class="nv prev" aria-label="Vorige foto">‹</button><img id="lbimg" alt=""><button type="button" class="nv next" aria-label="Volgende foto">›</button><span class="cnt" id="lbcnt"></span><img class="lblogo" src="/logo.png" alt="B-Spaansen"></div>
<script>
(function(){{var m=[].slice.call(document.querySelectorAll('.pgm')),th=[].slice.call(document.querySelectorAll('.th')),n=m.length,i=0;if(!n)return;
var lb=document.getElementById('lb'),li=document.getElementById('lbimg'),lc=document.getElementById('lbcnt'),pc=document.querySelector('#pgmain .cnt');
function show(k){{i=(k+n)%n;m.forEach(function(x,j){{x.hidden=j!==i}});th.forEach(function(x,j){{x.classList.toggle('on',j===i)}});if(pc)pc.textContent=(i+1)+' / '+n;if(lb.classList.contains('open')){{li.src=m[i].src;lc.textContent=(i+1)+' / '+n}}}}
th.forEach(function(b,j){{b.onclick=function(){{show(j)}}}});
document.querySelectorAll('.prev').forEach(function(b){{b.onclick=function(e){{e.stopPropagation();show(i-1)}}}});document.querySelectorAll('.next').forEach(function(b){{b.onclick=function(e){{e.stopPropagation();show(i+1)}}}});
document.getElementById('pgmain').addEventListener('click',function(e){{if(e.target.closest('.nv'))return;li.src=m[i].src;lb.classList.add('open');show(i)}});
function close(){{lb.classList.remove('open')}}document.querySelector('.lbback').onclick=close;lb.addEventListener('click',function(e){{if(e.target===lb)close()}});
document.addEventListener('keydown',function(e){{if(e.key==='Escape')close();if(e.key==='ArrowRight')show(i+1);if(e.key==='ArrowLeft')show(i-1)}});
var x0=null;[document.getElementById('pgmain'),lb].forEach(function(el){{el.addEventListener('touchstart',function(e){{x0=e.touches[0].clientX}},{{passive:true}});el.addEventListener('touchend',function(e){{if(x0===null)return;var d=e.changedTouches[0].clientX-x0;x0=null;if(Math.abs(d)>45)show(d<0?i+1:i-1)}},{{passive:true}})}});
show(0)}})();
</script>'''
    page = shell((f"{name} te koop – gebruikte heftruck | B-Spaansen" if t['hef'] else f"{name} te koop | B-Spaansen"), desc, f"{BASE}/heftruck/{t['slug']}.html", [ld, crumbs], body, t['fotos'][0] if t['fotos'] else None, extra_css=TRUCK_CSS)
    return page

def index_page(ts):
    ld = {"@context": "https://schema.org", "@type": "ItemList", "name": "Actuele voorraad gebruikte heftrucks",
          "itemListElement": [{"@type": "ListItem", "position": i, "url": f"{BASE}/heftruck/{t['slug']}.html", "name": title_of(t)} for i, t in enumerate(ts, 1)]}
    cards = ''
    for t in ts:
        img = f'<img src="{e(t["fotos"][0])}" alt="{e(title_of(t))}" loading="lazy">' if t['fotos'] else ''
        if t['status'] == 'verkocht' and img: img = f'<div class="sold">{img}<span class="sold-sticker">Verkocht</span></div>'
        meta = ' · '.join(x for x in [t['brand'], f"{fmt(t['hef'])} kg" if t['hef'] else '', f"{fmt(t['uren'])} uur" if t['uren'] else ''] if x)
        cards += f'<a class="card" href="/heftruck/{t["slug"]}.html">{img}<div><h2>{e(title_of(t))}</h2><p>{e(meta)}</p><p class="p">{"Verkocht" if t["status"] == "verkocht" else ("€ " + fmt(t["prijs"]) + " excl. btw" if t["prijs"] else "Prijs op aanvraag")}{" · Gereserveerd" if t["status"] == "gereserveerd" else ""}</p></div></a>'
    body = f'''<section class="hero"><div class="wrap"><div class="crumbs"><a href="/">Home</a> › Voorraad</div>
<h1>Gebruikte heftrucks <em>uit voorraad</em></h1>
<p class="sub">{len(ts)} machine{'s' if len(ts) != 1 else ''} beschikbaar · bijgewerkt {datetime.date.today().strftime('%d-%m-%Y')} · bezichtigen op afspraak in Wieringerwerf</p></div></section>
<main><div class="wrap"><div class="grid">{cards}</div>
<p style="margin-top:28px;color:var(--mut)">Niet gevonden wat je zoekt? <a href="/#contact">Vraag het ons</a> of app via <a href="{WA}Hallo%2C%20ik%20zoek%20een%20heftruck.">WhatsApp</a>. Meer weten over kopen, huren of inruilen? Lees de <a href="/faq.html">kennisbank</a>.</p></div></main>'''
    return shell(f"Voorraad gebruikte heftrucks ({len(ts)}) | B-Spaansen Wieringerwerf", "Actuele voorraad gebruikte heftrucks van B-Spaansen in Wieringerwerf: Toyota, Doosan en meer. Met foto's, prijs en specificaties.", BASE + "/voorraad.html", ld, body)

def sitemap(ts):
    urls = [('/', '1.0'), ('/voorraad.html', '0.9'), ('/faq.html', '0.8'), ('/bezoek-onze-locatie.html', '0.7')] + [(f'/{n}.html', '0.9') for n in LANDING] + [(f"/heftruck/{t['slug']}.html", '0.8') for t in ts]
    x = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    x += ''.join(f'  <url><loc>{BASE}{u}</loc><lastmod>{TODAY}</lastmod><priority>{p}</priority></url>\n' for u, p in urls)
    return x + '</urlset>\n'

if __name__ == '__main__':
    ts = load()
    d = os.path.join(ROOT, 'heftruck'); os.makedirs(d, exist_ok=True)
    for f in glob.glob(os.path.join(d, '*.html')): os.remove(f)
    for t in ts: open(os.path.join(d, t['slug'] + '.html'), 'w', encoding='utf-8').write(truck_page(t))
    open(os.path.join(ROOT, 'voorraad.html'), 'w', encoding='utf-8').write(index_page(ts))
    open(os.path.join(ROOT, 'sitemap.xml'), 'w', encoding='utf-8').write(sitemap(ts))
    print('trucks:', [t['slug'] for t in ts])
