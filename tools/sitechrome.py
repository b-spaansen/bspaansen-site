# -*- coding: utf-8 -*-
"""Gedeelde navigatie, footer, WhatsApp-knop en mobiele onderbalk, identiek aan de hoofdsite (index.html)."""
WA_GEN = 'https://wa.me/31629061612?text=Hallo%2C%20ik%20heb%20een%20vraag%20over%20jullie%20heftrucks.'

CSS = """
:root{--accent-dark:#d97706;--g100:#f4f6f9;--g200:#e2e8f0;--g400:#94a3b8}
#navbar{transform:translateZ(0);will-change:transform;backface-visibility:hidden;position:fixed;top:0;left:0;right:0;z-index:1000;background:var(--g100);border-bottom:2px solid var(--accent)}
body{padding-top:74px}html{scroll-padding-top:84px}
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
#navbar .nr{display:flex;align-items:center;gap:8px}
.lsw{position:relative}.lbtn{display:flex;align-items:center;gap:4px;background:var(--navy);border:0;color:#fff;border-radius:5px;padding:7px 9px;font-family:'Barlow Condensed',sans-serif;font-weight:700;font-size:12px;letter-spacing:.06em;cursor:pointer}
.ldd{display:none;position:absolute;right:0;top:calc(100% + 8px);background:#fff;border-radius:10px;box-shadow:0 8px 32px rgba(245,158,11,.25);min-width:180px;overflow:hidden;z-index:2100}.lsw.open .ldd{display:block}
.ldd button{display:flex;align-items:center;gap:12px;width:100%;border:0;background:#fff;padding:11px 16px;font-family:'Barlow',sans-serif;font-size:14px;font-weight:500;color:var(--navy);cursor:pointer;border-bottom:1px solid var(--g100);text-align:left}
.ldd button:hover{background:rgba(245,158,11,.08)}.ldd button.on{color:var(--accent);background:rgba(245,158,11,.12)}
#mm .lg{display:grid;grid-template-columns:1fr 1fr;gap:8px;padding:0 20px 24px}#mm .lg button{border:1.5px solid var(--g200);background:#fff;border-radius:8px;padding:10px;font-size:14px;font-weight:600;color:var(--navy);cursor:pointer;text-align:left}#mm .lg button.on{border-color:var(--accent);background:rgba(245,158,11,.12)}
#mm .ll{padding:6px 20px 10px;font-family:'Barlow Condensed',sans-serif;font-weight:700;font-size:13px;letter-spacing:.1em;text-transform:uppercase;color:var(--mut)}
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
.mobile-cta-bar{display:grid;grid-template-columns:1fr 1fr;position:fixed;left:0;right:0;bottom:0;z-index:900;border-top:1px solid rgba(10,22,40,.12);padding-bottom:env(safe-area-inset-bottom);background:var(--navy)}
.mobile-cta-bar a{display:flex;align-items:center;justify-content:center;gap:8px;padding:15px 8px;font-family:'Barlow Condensed',sans-serif;font-weight:800;font-size:16px;letter-spacing:.04em;text-transform:uppercase;text-decoration:none;min-height:54px}
.mobile-cta-call{background:var(--accent);color:var(--navy)}.mobile-cta-wa{background:#25d366;color:#fff}
body{padding-top:62px;padding-bottom:calc(60px + env(safe-area-inset-bottom))}}
@media(max-width:640px){.sf .fg{grid-template-columns:1fr 1fr}}
"""

import json, os
_I18N = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'chrome_i18n.json'), encoding='utf-8'))
LANGS = [('nl','🇳🇱','Nederlands'),('en','🇬🇧','English'),('de','🇩🇪','Deutsch'),('fr','🇫🇷','Français'),('es','🇪🇸','Español'),('it','🇮🇹','Italiano'),('ro','🇷🇴','Română'),('ru','🇷🇺','Русский')]

def _t(k): return _I18N['nl'][k]
def _a(k): return f'data-i18n="{k}"'

def nav():
    links = [('/', 'navHome', ''), ('/#voorraad', 'navStock', ''), ('/heftruck-huren.html', 'navRental', ''), ('/bezoek-onze-locatie.html', 'navShowroom', ''), ('/heftruck-verkopen-inruilen.html', 'navTrade', ''), ('/faq.html', 'navBlog', ''), ('/#contact', 'navContact', '')]
    li = ''.join(f'<li><a href="{h}" {_a(k)}>{_t(k)}</a></li>' for h, k, _ in links)
    icons = ['🏠', '🏗️', '⏱️', '🏭', '🔄', '📚', '✉️']
    ml = ''.join(f'<a href="{h}"><span>{ic}</span> <span {_a(k)}>{_t(k)}</span></a>' for (h, k, _), ic in zip(links, icons))
    dd = ''.join(f'<button type="button" data-l="{c}"><span>{f}</span><span>{n}</span></button>' for c, f, n in LANGS)
    lg = ''.join(f'<button type="button" data-l="{c}">{f} {n}</button>' for c, f, n in LANGS)
    return f'''<nav id="navbar"><div class="ni"><a class="nlogo" href="/"><img src="/logo.png" alt="B-Spaansen Heftrucks"></a>
<ul class="nl">{li}</ul>
<div class="nr"><a class="pb" href="tel:+31629061612" aria-label="Bel +31 6 29061612">📞 +31 6 29061612</a>
<div class="lsw" id="lsw"><button class="lbtn" id="lbtn" type="button" aria-label="Taal kiezen">🌐 <span id="lcode">NL</span> ▼</button><div class="ldd">{dd}</div></div></div>
<button class="hb" id="hb" type="button" aria-label="Menu openen"><span></span><span></span><span></span></button></div>
<div id="mm"><div class="pnl"><div class="mh"><a href="/"><img src="/logo.png" alt="B-Spaansen"></a><button class="mx" id="mx" type="button" aria-label="Menu sluiten">✕</button></div>
<div class="ml">{ml}</div>
<a class="mp" href="tel:+31629061612">☎ +31 6 29061612</a>
<div class="ll" {_a('langLabel')}>{_t('langLabel')}</div><div class="lg">{lg}</div></div></div></nav>
<script>(function(){{var D={json.dumps(_I18N, ensure_ascii=False, separators=(',',':'))};
var m=document.getElementById('mm'),sw=document.getElementById('lsw');function o(v){{m.classList.toggle('open',v)}}
document.getElementById('hb').onclick=function(){{o(true)}};document.getElementById('mx').onclick=function(){{o(false)}};m.addEventListener('click',function(e){{if(e.target===m)o(false)}});
document.getElementById('lbtn').onclick=function(e){{e.stopPropagation();sw.classList.toggle('open')}};document.addEventListener('click',function(){{sw.classList.remove('open')}});
function ap(L){{var d=D[L]||D.nl;document.querySelectorAll('[data-i18n]').forEach(function(el){{var v=d[el.getAttribute('data-i18n')];if(v)el.textContent=v}});
document.querySelectorAll('[data-l]').forEach(function(b){{b.classList.toggle('on',b.getAttribute('data-l')===L)}});document.getElementById('lcode').textContent=L.toUpperCase();document.documentElement.lang=L}}
function go(L){{try{{localStorage.setItem('bspaansen_lang',L)}}catch(e){{}}ap(L);sw.classList.remove('open');o(false)}}
document.querySelectorAll('[data-l]').forEach(function(b){{b.onclick=function(){{go(b.getAttribute('data-l'))}}}});
var c='nl';try{{c=localStorage.getItem('bspaansen_lang')||'nl'}}catch(e){{}}if(!D[c])c='nl';ap(c)}})();</script>'''

def footer():
    cols = lambda items: ''.join(f'<li><a href="{h}" {_a(k) if k else ""}>{_t(k) if k else x}</a></li>' for h, k, x in items)
    nv = [('/', 'navHome', ''), ('/#voorraad', 'navStock', ''), ('/voorraad.html', 'ftStock', ''), ('/gebruikte-heftruck-kopen.html', 'ftBuy', ''), ('/heftruck-verkopen-inruilen.html', 'tradeSell', ''), ('/heftruck-huren.html', 'svcRent', ''), ('/heftruckdealer-noord-holland.html', 'ftDealer', ''), ('/heftruck-kopen-gids.html', '', 'Heftruck koopgids'), ('/faq.html', 'navBlog', ''), ('/#contact', 'navContact', '')]
    aa = [('/#voorraad', k, '') for k in ('footerElec', 'footerDiesel', 'footerGas', 'footerReach', 'footerPallet')]
    ds = [('/heftruck-verkopen-inruilen.html', 'tradeSell', ''), ('/heftruck-verkopen-inruilen.html', 'tradeTrade', ''), ('/heftruck-huren.html', 'svcRent', ''), ('/bezoek-onze-locatie.html', 'navShowroom', ''), ('/#contact', 'footerAdvice', '')]
    return f'''<footer class="sf"><div class="fw"><div class="fg"><div>
<a href="/"><img class="flogo" src="/logo.png" alt="B-Spaansen Heftrucks"></a>
<p class="fd" {_a('footerDesc')}>{_t('footerDesc')}</p>
<div class="fa"><div>Schelphorst 22, A1</div><div>1771 SL Wieringerwerf</div><a href="tel:+31629061612">+31 6 29061612</a><a href="mailto:Barryspaansen@gmail.com">Barryspaansen@gmail.com</a></div></div>
<div><h4 {_a('footerNav')}>{_t('footerNav')}</h4><ul>{cols(nv)}</ul></div>
<div><h4 {_a('footerStock')}>{_t('footerStock')}</h4><ul>{cols(aa)}</ul></div>
<div><h4 {_a('footerServices')}>{_t('footerServices')}</h4><ul>{cols(ds)}</ul></div></div>
<div class="fb"><span {_a('footerCopy')}>{_t('footerCopy')}</span><span>Open donderdag t/m zondag, 08:00 – 19:00</span></div></div></footer>'''

def mbar(wa=WA_GEN):
    return f'<div class="mobile-cta-bar" role="navigation" aria-label="Snel contact"><a href="tel:+31629061612" class="mobile-cta-call"><span>📞</span><span>+31 6 29061612</span></a><a href="{wa}" target="_blank" rel="noopener" class="mobile-cta-wa"><span>💬</span><span data-i18n="barWa">WhatsApp</span></a></div>'

def sticky(wa=WA_GEN):
    return f'<a href="{wa}" target="_blank" rel="noopener" class="wasticky" aria-label="WhatsApp direct"><span class="wi">💬</span><span data-i18n="waSticky">WhatsApp direct</span></a>'
