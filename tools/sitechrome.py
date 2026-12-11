# -*- coding: utf-8 -*-
"""Gedeelde navigatie, footer, WhatsApp-knop en mobiele onderbalk, identiek aan de hoofdsite (index.html)."""
WA_GEN = 'https://wa.me/31629061612?text=Hallo%2C%20ik%20heb%20een%20vraag%20over%20jullie%20heftrucks.'

CSS = """
:root{--accent-dark:#d97706;--g100:#f4f6f9;--g200:#e2e8f0;--g400:#94a3b8}
#navbar{position:sticky;top:0;z-index:1000;background:var(--g100);border-bottom:2px solid var(--accent)}
#navbar .ni{display:flex;align-items:center;padding:10px 24px;max-width:1400px;margin:0 auto}
#navbar .nlogo img{height:52px;width:auto;display:block}
#navbar .nl{display:flex;align-items:center;gap:2px;list-style:none;flex:1;padding-left:32px}
#navbar .nl a{color:var(--navy);text-decoration:none;font-family:'Barlow Condensed',sans-serif;font-size:14.5px;font-weight:700;padding:7px 10px;border-radius:8px;letter-spacing:.02em;white-space:nowrap;transition:all .2s}
#navbar .nl a:hover{color:var(--accent);background:rgba(245,158,11,.07)}
#navbar .nr{margin-left:auto}
#navbar .pb{display:flex;align-items:center;gap:6px;background:var(--accent);border:1.5px solid var(--accent);color:var(--navy);border-radius:6px;padding:8px 14px;font-family:'Barlow Condensed',sans-serif;font-weight:800;font-size:13.5px;letter-spacing:.03em;text-decoration:none;box-shadow:0 2px 10px rgba(245,158,11,.3);white-space:nowrap}
#navbar .pb:hover{background:var(--accent-dark);border-color:var(--accent-dark)}
#navbar .hb{display:none;flex-direction:column;gap:5px;cursor:pointer;padding:8px;border:0;background:none;margin-left:auto}
#navbar .hb span{display:block;width:24px;height:2.5px;background:var(--navy);border-radius:2px}
#mm{display:none;position:fixed;inset:0;z-index:2000;background:rgba(10,22,40,.5)}#mm.open{display:block}
#mm .pnl{position:absolute;top:0;right:0;width:min(320px,85vw);height:100%;background:#fff;display:flex;flex-direction:column;overflow-y:auto}
#mm .mh{display:flex;align-items:center;justify-content:space-between;padding:16px 20px;border-bottom:2px solid var(--accent)}
#mm .mh img{height:40px;width:auto}
#mm .mx{border:0;background:var(--navy);color:#fff;width:36px;height:36px;border-radius:50%;font-size:16px;cursor:pointer}
#mm .ml{display:flex;flex-direction:column;padding:8px 0;flex:1}
#mm .ml a{color:var(--navy);text-decoration:none;font-family:'Barlow Condensed',sans-serif;font-size:17px;font-weight:700;letter-spacing:.02em;padding:14px 20px;border-bottom:1px solid var(--g200)}
#mm .mp{margin:16px 20px 24px;background:var(--accent);color:var(--navy);text-align:center;text-decoration:none;font-family:'Barlow Condensed',sans-serif;font-weight:800;font-size:18px;padding:14px;border-radius:8px}
.sf{background:#060e1a;color:var(--g400);padding:60px 0 24px;border-top:3px solid var(--accent);font-size:14px}
.sf .fw{max-width:1200px;margin:0 auto;padding:0 24px}
.sf .fg{display:grid;grid-template-columns:2fr 1fr 1fr 1fr;gap:48px;margin-bottom:48px}
.sf .fd{line-height:1.7;font-weight:300;max-width:280px;margin-top:14px}
.sf .fa{margin-top:20px;line-height:1.9;font-weight:300}
.sf .fa div{color:#fff;font-weight:500}
.sf a{color:var(--g400);text-decoration:none}.sf a:hover{color:var(--accent)}
.sf .fa a{color:var(--accent);display:block}
.sf h4{font-family:'Barlow Condensed',sans-serif;font-weight:700;font-size:13px;letter-spacing:.12em;text-transform:uppercase;color:#fff;margin-bottom:20px}
.sf ul{list-style:none;display:flex;flex-direction:column;gap:10px}
.sf .fb{border-top:1px solid rgba(255,255,255,.08);padding-top:24px;display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:16px;font-size:13px}
.sf .flogo{height:48px;width:auto;display:block;background:#fff;border-radius:8px;padding:4px 10px}
.wasticky{position:fixed;bottom:28px;right:28px;z-index:999;background:#25d366;border-radius:40px;padding:14px 22px;display:flex;align-items:center;gap:10px;box-shadow:0 4px 20px rgba(37,211,102,.5);text-decoration:none;color:#fff;font-family:'Barlow Condensed',sans-serif;font-weight:800;font-size:16px;letter-spacing:.03em;text-transform:uppercase}
.wasticky .wi{font-size:24px;line-height:1}
.mobile-cta-bar{display:none}
@media(max-width:1100px){#navbar .pb{padding:6px 8px}}
@media(max-width:968px){
#navbar .nl,#navbar .nr{display:none}#navbar .hb{display:flex}#navbar .nlogo img{height:44px}#navbar .ni{padding:8px 16px}
.sf .fg{grid-template-columns:1fr 1fr;gap:28px 20px;margin-bottom:28px}.sf .fg>:first-child{grid-column:1/-1}
.sf .fb{flex-direction:column;align-items:flex-start;gap:10px}.sf li{padding:3px 0}
.wasticky{display:none}
.mobile-cta-bar{display:grid;grid-template-columns:1fr 1fr;position:fixed;left:0;right:0;bottom:0;z-index:1500;border-top:1px solid rgba(10,22,40,.12);padding-bottom:env(safe-area-inset-bottom);background:var(--navy)}
.mobile-cta-bar a{display:flex;align-items:center;justify-content:center;gap:8px;padding:15px 8px;font-family:'Barlow Condensed',sans-serif;font-weight:800;font-size:16px;letter-spacing:.04em;text-transform:uppercase;text-decoration:none;min-height:54px}
.mobile-cta-call{background:var(--accent);color:var(--navy)}.mobile-cta-wa{background:#25d366;color:#fff}
body{padding-bottom:calc(60px + env(safe-area-inset-bottom))}}
@media(max-width:640px){.sf .fg{grid-template-columns:1fr 1fr}}
"""

def nav():
    return '''<nav id="navbar"><div class="ni"><a class="nlogo" href="/"><img src="/logo.png" alt="B-Spaansen Heftrucks"></a>
<ul class="nl"><li><a href="/">Home</a></li><li><a href="/#voorraad">Voorraad</a></li><li><a href="/heftruck-huren.html">Heftruck Huren</a></li><li><a href="/bezoek-onze-locatie.html">Showroom</a></li><li><a href="/heftruck-verkopen-inruilen.html">Verkopen / Inruilen</a></li><li><a href="/faq.html">Kennisbank</a></li><li><a href="/#contact">Contact</a></li></ul>
<div class="nr"><a class="pb" href="tel:+31629061612" aria-label="Bel +31 6 29061612">📞 +31 6 29061612</a></div>
<button class="hb" id="hb" type="button" aria-label="Menu openen"><span></span><span></span><span></span></button></div>
<div id="mm"><div class="pnl"><div class="mh"><a href="/"><img src="/logo.png" alt="B-Spaansen"></a><button class="mx" id="mx" type="button" aria-label="Menu sluiten">✕</button></div>
<div class="ml"><a href="/">🏠 Home</a><a href="/#voorraad">🏗️ Voorraad</a><a href="/heftruck-huren.html">⏱️ Heftruck Huren</a><a href="/bezoek-onze-locatie.html">🏭 Showroom</a><a href="/heftruck-verkopen-inruilen.html">🔄 Verkopen / Inruilen</a><a href="/faq.html">📚 Kennisbank</a><a href="/#contact">✉️ Contact</a></div>
<a class="mp" href="tel:+31629061612">☎ +31 6 29061612</a></div></div></nav>
<script>(function(){var m=document.getElementById('mm');function o(v){m.classList.toggle('open',v)}document.getElementById('hb').onclick=function(){o(true)};document.getElementById('mx').onclick=function(){o(false)};m.addEventListener('click',function(e){if(e.target===m)o(false)})})();</script>'''

def footer():
    return '''<footer class="sf"><div class="fw"><div class="fg"><div>
<a href="/"><img class="flogo" src="/logo.png" alt="B-Spaansen Heftrucks"></a>
<p class="fd">Specialist in de inkoop en verkoop van gebruikte heftrucks. Betrouwbaar, eerlijk en persoonlijk.</p>
<div class="fa"><div>Schelphorst 22, A1</div><div>1771 SL Wieringerwerf</div><a href="tel:+31629061612">+31 6 29061612</a><a href="mailto:Barryspaansen@gmail.com">Barryspaansen@gmail.com</a></div></div>
<div><h4>Navigatie</h4><ul><li><a href="/">Home</a></li><li><a href="/#voorraad">Voorraad</a></li><li><a href="/voorraad.html">Voorraad-overzicht</a></li><li><a href="/gebruikte-heftruck-kopen.html">Gebruikte heftruck kopen</a></li><li><a href="/heftruck-verkopen-inruilen.html">Verkopen of inruilen</a></li><li><a href="/heftruck-huren.html">Heftruck huren</a></li><li><a href="/heftruckdealer-noord-holland.html">Dealer Noord-Holland</a></li><li><a href="/heftruck-kopen-gids.html">Heftruck koopgids</a></li><li><a href="/faq.html">Kennisbank</a></li><li><a href="/#contact">Contact</a></li></ul></div>
<div><h4>Aanbod</h4><ul><li><a href="/#voorraad">Elektrische heftrucks</a></li><li><a href="/#voorraad">Dieselheftrucks</a></li><li><a href="/#voorraad">Gasheftrucks</a></li><li><a href="/#voorraad">Reachtrucks</a></li><li><a href="/#voorraad">Pallettransporters</a></li></ul></div>
<div><h4>Diensten</h4><ul><li><a href="/heftruck-verkopen-inruilen.html">Heftruck verkopen</a></li><li><a href="/heftruck-verkopen-inruilen.html">Heftruck inruilen</a></li><li><a href="/heftruck-huren.html">Heftruck huren</a></li><li><a href="/bezoek-onze-locatie.html">Showroom</a></li><li><a href="/#contact">Advies op maat</a></li></ul></div></div>
<div class="fb"><span>© 2026 B-Spaansen In- en Verkoop Heftrucks · Alle rechten voorbehouden</span><span>Open donderdag t/m zondag, 08:00 – 19:00</span></div></div></footer>'''

def mbar(wa=WA_GEN):
    return f'<div class="mobile-cta-bar" role="navigation" aria-label="Snel contact"><a href="tel:+31629061612" class="mobile-cta-call"><span>📞</span><span>+31 6 29061612</span></a><a href="{wa}" target="_blank" rel="noopener" class="mobile-cta-wa"><span>💬</span><span>WhatsApp</span></a></div>'

def sticky(wa=WA_GEN):
    return f'<a href="{wa}" target="_blank" rel="noopener" class="wasticky" aria-label="WhatsApp direct"><span class="wi">💬</span><span>WhatsApp direct</span></a>'
