#!/usr/bin/env python3
"""Generates the static pages. Run: python3 tools/build.py  (output is committed; Netlify needs no build)."""
import os, re, html
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = "https://naddysstudio.com"
IG = "https://www.instagram.com/naddys_studio/"
YT = "https://www.youtube.com/@Naddys_Studio"

CSS = """:root{--bg:#09090b;--card:#141417;--line:#26262b;--red:#6ec4ff;--red2:#3a9de0;--txt:#f5f1ee;--mut:#a3a0a0}
*{box-sizing:border-box}html{scroll-behavior:smooth}body{margin:0;background:radial-gradient(1100px 520px at 50% -160px,#10324b,transparent),var(--bg);color:var(--txt);font:17px/1.65 -apple-system,system-ui,"Segoe UI",Roboto,sans-serif;padding:0 0 env(safe-area-inset-bottom);-webkit-font-smoothing:antialiased;overflow-x:clip}
.wrap{max-width:1240px;margin:0 auto;padding:0 18px}.follow{display:grid;grid-template-columns:1fr;gap:16px;max-width:900px;margin:0 auto}@media(min-width:760px){.follow{grid-template-columns:1fr 1fr}}
.fcol{background:#111114;border:1px solid #26262b;border-radius:18px;padding:24px;display:flex;flex-direction:column;gap:10px;align-items:flex-start;min-width:0}.fcol h3{margin:0;font-size:22px}.fcol p{margin:0 0 6px;color:var(--mut);line-height:1.55}.fk{font-size:12px;letter-spacing:2px;text-transform:uppercase;font-weight:800;color:#6ec4ff}
.fb .sub3{border-left:3px solid #6ec4ff;padding:2px 0 2px 14px;margin:16px 0 22px;color:#f5f1ee;line-height:1.55;font-size:16px;max-width:44ch}.fb .sub3 b{display:block;color:#6ec4ff;font-size:13px;letter-spacing:1.5px;text-transform:uppercase;margin-bottom:4px}.fb .sub3 a{color:#6ec4ff;font-weight:700}
.afig{margin:22px 0}.afig img{width:100%;height:auto;aspect-ratio:16/9;object-fit:cover;border-radius:16px;display:block;border:1px solid #26262b}.afig.phero{margin-top:0}
.intoc .th{font-weight:800;letter-spacing:2px;font-size:12px;text-transform:uppercase;color:#6ec4ff}.intoc{background:#111114;border:1px solid #26262b;border-radius:14px;padding:16px 20px;margin:18px 0}.intoc ol{margin:8px 0 0 18px;padding:0}.intoc li{margin:4px 0}.intoc a{color:#6ec4ff}
.read{max-width:760px;margin:0}a{color:var(--red)}img{max-width:100%}
.topbar{position:sticky;top:0;z-index:20;background:rgba(9,9,11,.82);backdrop-filter:blur(14px);-webkit-backdrop-filter:blur(14px);border-bottom:1px solid var(--line)}
nav{display:flex;align-items:center;justify-content:space-between;padding:12px 0;gap:8px;max-width:1240px;margin:0 auto}
nav .brand{display:flex;align-items:center;gap:8px;text-decoration:none}nav .brand img.i{width:43px;height:auto}nav .brand img.n{width:130px;height:auto}
nav .links{display:flex;gap:6px;font-size:15px;align-items:center}nav .links a{color:var(--txt);text-decoration:none;padding:7px 11px;border-radius:999px}nav .links a.on{color:#06121a;background:var(--red);font-weight:700}
@media(max-width:560px){nav{flex-wrap:wrap;row-gap:8px}nav .brand{order:1}nav .brand img.i{width:40px}nav .brand img.n{width:120px}nav .soc{order:2;margin-left:auto}nav .links{order:3;width:100%;margin-left:0!important;justify-content:space-between}nav .links a{padding:7px 10px;font-size:15px}nav .soc a{width:34px;height:34px}nav .soc svg{width:17px;height:17px}}
nav .soc{display:flex;gap:4px;margin-left:6px}nav .soc a{display:flex;align-items:center;justify-content:center;width:36px;height:36px;border-radius:50%;color:var(--txt);border:1px solid var(--line);padding:0}nav .soc a:hover{color:var(--red);border-color:var(--red)}
nav .links a.shop{border:1px solid var(--red);color:var(--red)}nav .links a.shop.on{color:#06121a}
h1{font-size:34px;line-height:1.15;margin:28px 0 10px;letter-spacing:-.5px}h2{font-size:26px;line-height:1.2;margin:40px 0 10px;letter-spacing:-.3px}h3{font-size:19px;margin:22px 0 4px}
p,li{color:#e9e4e0}.mut{color:var(--mut)}.lead{font-size:19px;color:var(--txt)}
.eyebrow{font-size:12px;letter-spacing:2px;text-transform:uppercase;color:var(--red);font-weight:800;margin:0 0 10px}
.btn{display:inline-block;margin:8px 8px 0 0;padding:14px 24px;border-radius:14px;background:linear-gradient(135deg,var(--red),var(--red2));color:#04131d;font-weight:800;text-decoration:none}
.btn.o{background:transparent;border:1.5px solid var(--red);color:var(--red)}
.box{background:var(--card);border:1px solid var(--line);border-left:3px solid var(--red);border-radius:14px;padding:14px 16px;margin:22px 0;font-size:15.5px}
.box b.t{display:block;color:var(--red);font-size:12px;letter-spacing:1.5px;text-transform:uppercase;margin-bottom:6px}
.hero{display:grid;gap:26px;padding:34px 0 10px;align-items:center}
.hero .ph{position:relative;border-radius:26px;overflow:hidden;border:1px solid var(--line);box-shadow:0 30px 80px rgba(0,0,0,.55),0 0 0 1px rgba(110,196,255,.08)}
.hero .ph img{display:block;width:100%;height:auto}
.hero .ph:after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,transparent 55%,rgba(9,9,11,.55))}
.hero h1{font-size:40px;margin:6px 0 12px}.hero h1 em{font-style:normal;color:var(--red)}
@media(min-width:820px){.hero{grid-template-columns:1.05fr .95fr;gap:46px;padding:60px 0 26px}.hero h1{font-size:56px}.hero .ph{order:2}}
.stats{display:grid;grid-template-columns:repeat(3,1fr);gap:10px;margin:22px 0 6px}
.stats div{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:14px 8px;text-align:center}
.stats b{display:block;font-size:26px;color:var(--red);line-height:1.1}.stats span{font-size:12.5px;color:var(--mut)}
.cards{display:grid;gap:16px;margin:18px 0}@media(min-width:700px){.cards.two{grid-template-columns:1fr 1fr}.cards.three{grid-template-columns:1fr 1fr}}@media(min-width:1000px){.cards.three{grid-template-columns:repeat(3,1fr)}}
a.c{display:block;background:var(--card);border:1px solid var(--line);border-radius:18px;overflow:hidden;text-decoration:none;color:var(--txt);transition:transform .15s,border-color .15s}
a.c:hover{transform:translateY(-3px);border-color:var(--red)}
a.c .cv{aspect-ratio:16/10;background:#1b1b20 center/cover no-repeat}a.c .cb{padding:14px 16px 16px}
a.c b{display:block;font-size:18px;line-height:1.3;margin:4px 0 6px}a.c span.d{color:var(--mut);font-size:14.5px;display:block}
.tag{font-size:11px;letter-spacing:1.5px;text-transform:uppercase;color:var(--red);font-weight:800}
.pillars{display:grid;gap:12px;margin:14px 0}@media(min-width:700px){.pillars{grid-template-columns:repeat(3,1fr)}}
.pillars div{background:var(--card);border:1px solid var(--line);border-radius:16px;padding:16px}.pillars b{display:block;font-size:17px;margin-bottom:4px}.pillars span{color:var(--mut);font-size:14.5px}
.story{position:relative;border-radius:26px;overflow:hidden;margin:34px 0;min-height:520px;display:flex;align-items:flex-end;border:1px solid var(--line)}
.story img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:60% 12%}
.story:before{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(9,9,11,.1) 20%,rgba(9,9,11,.92));z-index:1}
.story .tx{position:relative;z-index:2;padding:26px 22px;max-width:560px}.story h2{margin:0 0 8px}
.abouthero{display:grid;gap:24px;padding:30px 0}@media(min-width:820px){.abouthero{grid-template-columns:420px 1fr;gap:56px;align-items:center;justify-content:start}}
.abouthero img{width:100%;height:auto;max-height:520px;object-fit:cover;object-position:50% 18%;border-radius:24px;border:1px solid var(--line);display:block}
.meta{color:var(--mut);font-size:14px}
.cta{background:linear-gradient(135deg,#0f2a3d,#12161c);border:1px solid var(--line);border-radius:24px;padding:28px 22px;margin:40px 0;text-align:center}.cta h2{margin:0 0 6px}
footer{border-top:1px solid var(--line);margin-top:50px;padding:24px 0 36px;color:var(--mut);font-size:13.5px;text-align:center}footer a{color:var(--txt)}footer p{margin:6px 0}
.fb{margin:0 calc(50% - 50vw);position:relative;overflow:hidden;background:#000}
.fb{display:flex;flex-direction:column}.fb .in{max-width:1240px;margin:0 auto;padding:0 18px;position:relative;z-index:2;width:100%}
.fb .ph{position:relative;height:460px;width:100%;z-index:1}
.fb .ph img{width:100%;height:100%;object-fit:cover;object-position:60% 10%;display:block}
.fb .ph:after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,0) 45%,#000 96%)}
.fb .tx{padding:0 0 30px;margin-top:-110px;position:relative}
.fb h1{font-family:Anton,Impact,"Arial Narrow",sans-serif;font-weight:400;text-transform:uppercase;font-size:46px;line-height:1.04;letter-spacing:.5px;margin:0 0 12px}
.fb h1 em{font-style:normal;color:var(--red)}
.fb .sub{font-size:18px;color:#f5f1ee;max-width:34ch;margin:0 0 10px}.fb .sub2{font-size:16px;color:#cfc9c5;max-width:40ch;margin:0 0 6px}
@media(min-width:820px){.fb{min-height:720px;display:flex;align-items:center}.fb .in{width:100%}.fb .ph{position:absolute;top:0;bottom:0;height:auto;left:auto;right:max(0px,calc((100vw - 1240px)/2));width:min(760px,56vw)}.fb .ph img{object-position:50% 6%;-webkit-mask-image:linear-gradient(90deg,transparent 0,#000 32%,#000 86%,transparent 100%);mask-image:linear-gradient(90deg,transparent 0,#000 32%,#000 86%,transparent 100%)}.fb .ph:after{background:linear-gradient(180deg,transparent 88%,#000)}.fb .tx{padding:56px 0;margin-top:0;max-width:600px}.fb h1{font-size:66px}.fb .sub{max-width:40ch;font-size:20px}.fb .sub2{max-width:46ch;font-size:17px}}
.band{margin:0 calc(50% - 50vw);padding:44px 0}.band>.bi{max-width:1240px;margin:0 auto;padding:0 18px}
.band.blue{background:#0d0d10;border-top:1px solid var(--line);border-bottom:1px solid var(--line);padding:30px 0}
.band.blue .stats{margin:0;gap:0}.band.blue .stats div{background:transparent;border:0;border-radius:0;padding:6px 8px}.band.blue .stats div+div{border-left:1px solid var(--line)}
.band.blue .stats b{color:var(--red);font-size:40px}.band.blue .stats span{color:var(--mut);font-size:14px}
.band.alt{background:#101014;border-top:1px solid var(--line);border-bottom:1px solid var(--line)}
.band.deep{background:#0d0d10;border-top:1px solid var(--line)}
.band h2:first-child{margin-top:0}

.pagehead{margin:0 calc(50% - 50vw);background:radial-gradient(900px 300px at 80% -80px,#12384f,transparent),#000;padding:46px 0 38px;border-bottom:1px solid var(--line)}
.pagehead .bi{max-width:1240px;margin:0 auto;padding:0 18px}
.pagehead h1{font-family:Anton,Impact,"Arial Narrow",sans-serif;font-weight:400;text-transform:uppercase;font-size:40px;line-height:1.08;letter-spacing:.5px;margin:0 0 10px;max-width:22ch}
.pagehead .lead{margin:0;max-width:60ch;color:#d8d2ce}.pagehead .meta{margin:12px 0 0}
@media(min-width:820px){.pagehead{padding:70px 0 56px}.pagehead h1{font-size:64px}}
.artgrid{display:grid;gap:36px;padding:30px 0 10px}@media(min-width:1000px){.artgrid{grid-template-columns:minmax(0,1fr) 340px;gap:56px}}
.side{display:grid;gap:16px;align-content:start}@media(min-width:1000px){.side{position:sticky;top:86px}}
.side .box{margin:0}.side img.me{width:100%;max-height:260px;object-fit:cover;object-position:50% 12%;border-radius:14px;display:block;margin-bottom:10px}
.side ul{margin:6px 0 0;padding-left:18px}.side li{font-size:15px;margin:6px 0}
.chipsrow{display:flex;gap:8px;flex-wrap:wrap;margin:6px 0 14px}.chipb{padding:8px 16px;border-radius:999px;border:1px solid var(--line);background:var(--card);color:var(--txt);font-size:15px;cursor:pointer;font-family:inherit}.chipb.on{background:var(--red);border-color:var(--red);color:#06121a;font-weight:700}
a.c .cv.g{display:flex;align-items:flex-end;padding:14px 16px;font-family:Anton,Impact,sans-serif;font-size:34px;letter-spacing:1px;text-transform:uppercase;color:rgba(255,255,255,.92);background-image:linear-gradient(135deg,#0f2a3d,#0b0b0e)}
.shopgrid{display:grid;gap:16px;margin:16px 0 30px}@media(min-width:620px){.shopgrid{grid-template-columns:1fr 1fr}}@media(min-width:1000px){.shopgrid{grid-template-columns:repeat(3,1fr)}}
.pcard{background:var(--card);border:1px solid var(--line);border-radius:18px;overflow:hidden;display:flex;flex-direction:column}.pcard.hl{border-color:var(--red);box-shadow:0 0 0 2px var(--red)}
.pcard .img{aspect-ratio:1/1;background:#1d1d20 center/cover no-repeat;display:flex;align-items:center;justify-content:center;font-size:44px}.pcard .b{padding:14px 16px 16px;display:flex;flex-direction:column;gap:6px;flex:1}
.pcard h3{margin:0;font-size:17px;line-height:1.3}.pcard p{margin:0;color:var(--mut);font-size:14.5px;flex:1}.pcard .btn{text-align:center;display:block;margin:8px 0 0}
.searchi{width:100%;margin:6px 0 14px;padding:14px;border-radius:12px;border:1px solid var(--line);background:var(--card);color:var(--txt);font-size:16px}
article.read h2{margin-top:34px}article.read p,article.read li{font-size:18px}
"""

SOC = f'''<div class="soc"><a href="{IG}" aria-label="Instagram" rel="noopener"><svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="2"><rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4"/><circle cx="17.3" cy="6.7" r="1" fill="currentColor" stroke="none"/></svg></a><a href="{YT}" aria-label="YouTube" rel="noopener"><svg viewBox="0 0 24 24" width="22" height="22" fill="currentColor"><path d="M21.6 7.2a2.5 2.5 0 0 0-1.8-1.8C18.2 5 12 5 12 5s-6.2 0-7.8.4A2.5 2.5 0 0 0 2.4 7.2C2 8.8 2 12 2 12s0 3.2.4 4.8a2.5 2.5 0 0 0 1.8 1.8C5.8 19 12 19 12 19s6.2 0 7.8-.4a2.5 2.5 0 0 0 1.8-1.8c.4-1.6.4-4.8.4-4.8s0-3.2-.4-4.8zM10 15V9l5.2 3z"/></svg></a></div>'''
NAV = [("Home","/"),("Shop","/shop/"),("Articles","/articles/"),("About","/about/")]

def page(path, title, desc, body, active="", extra_head="", article=None, og_title=None):
    url = SITE + path
    nav = "".join(f'<a href="{h}" class="{"shop " if n=="Shop" else ""}{"on" if n==active else ""}">{n}</a>' for n,h in NAV)
    ld = ""
    if article:
        ld = ('<script type="application/ld+json">{"@context":"https://schema.org","@type":"Article","headline":%s,"description":%s,"datePublished":"%s","author":{"@type":"Person","name":"Nadeem"},"publisher":{"@type":"Organization","name":"Naddys Studio","logo":{"@type":"ImageObject","url":"%s/logo.png"}},"mainEntityOfPage":"%s","image":"%s/og.png"}</script>'
              % (jsq(title), jsq(desc), article, SITE, url, SITE))
    out = f"""<!doctype html>
<html lang="en"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}">
<link rel="canonical" href="{url}">
<link rel="icon" href="/favicon.png"><link rel="apple-touch-icon" href="/apple-touch-icon.png">
<meta name="theme-color" content="#0b0b0c">
<meta property="og:type" content="{'article' if article else 'website'}"><meta property="og:site_name" content="Naddys Studio">
<meta property="og:title" content="{html.escape(og_title or title)}"><meta property="og:description" content="{html.escape(desc)}">
<meta property="og:url" content="{url}"><meta property="og:image" content="{SITE}/og.png">
<meta name="twitter:card" content="summary_large_image">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Anton&display=swap" rel="stylesheet">
<meta name="p:domain_verify" content="bf143660978779c0032cf974eb4e7fb2"/>
<!-- GOOGLE_SITE_VERIFICATION -->
{ld}{extra_head}
<style>{CSS}</style></head><body><div class="topbar"><div class="wrap"><nav><a class="brand" href="/"><img class="i" src="/logo-icon.png" alt=""><img class="n" src="/logo-name.png" alt="Naddys Studio"></a><div class="links" style="margin-left:auto">{nav}</div>{SOC}</nav></div></div>
<div class="wrap"><main>
{"<div class=read>"+body+"</div>" if path in ("/disclosure/","/privacy/","/contact/") else body}
</main>
<footer>
<p>As an Amazon Associate I earn from qualifying purchases.</p>
<p>Not medical advice. Check with your doctor before starting any supplement or new exercise plan.</p>
<p><a href="{IG}">Instagram</a> &middot; <a href="{YT}">YouTube</a></p>
<p><a href="/about/">About</a> &middot; <a href="/disclosure/">Disclosure</a> &middot; <a href="/privacy/">Privacy</a> &middot; <a href="/contact/">Contact</a></p>
</footer></div></body></html>"""
    d = os.path.join(ROOT, path.strip("/"))
    os.makedirs(d, exist_ok=True)
    open(os.path.join(d, "index.html"), "w").write(out)

def jsq(s):
    import json; return json.dumps(s)

ARTICLES = []

COVPOS={"how-to-choose-a-whey-protein":"50% 8%"}
COVERS={"creatine-monohydrate-guide":"/images/topics/creatine-cover.jpg","progressive-overload-no-results-gym":"/images/topics/overload-cover.jpg","magnesium-for-sleep-and-recovery":"/images/topics/magnesium-sleep.jpg","how-to-choose-a-whey-protein":"/images/brand/naddy-kitchen.jpg","fasted-morning-walk-fat-loss":"/images/topics/fasted-walk.jpg","visceral-fat-belly-fat-explained":"/images/topics/visceral-fat.jpg","eat-in-the-right-order-blood-sugar":"/images/topics/food-order.jpg","why-fat-loss-stopped-plateau":"/images/topics/plateau.jpg","5-habits-stay-lean-full-time-job":"/images/topics/habits.jpg","4-things-wrecking-sleep-and-fat-loss":"/images/topics/sleep.jpg","cardio-or-weights-for-fat-loss":"/images/topics/cardio-weights.jpg","festive-season-without-gaining-fat":"/images/topics/festive.jpg","intermittent-fasting-does-it-work":"/images/topics/fasting.jpg","lose-12-kg-fast-without-losing-muscle":"/images/topics/lose-12-kg-fast-without-losing-muscle-cover.jpg","lean-bulk-desk-job-build-muscle-without-belly-fat":"/images/topics/lean-bulk-desk-job-build-muscle-without-belly-fat-cover.jpg","supplements-that-work-and-ones-to-skip":"/images/topics/supplements-that-work-and-ones-to-skip-cover.jpg","broiler-chicken-myths-and-real-concern":"/images/topics/broiler-chicken-myths-and-real-concern-cover.jpg","egg-myths-india-plastic-hormone-fresh":"/images/topics/egg-myths-india-plastic-hormone-fresh-cover.jpg","gym-five-days-not-growing-4-numbers":"/images/topics/gym-five-days-not-growing-4-numbers-cover.jpg"}
CATS={}
def pagehead(eyebrow, title, lead="", meta=""):
    return f'<div class="pagehead"><div class="bi"><p class="eyebrow">{eyebrow}</p><h1>{html.escape(title)}</h1>' + (f'<p class="lead">{lead}</p>' if lead else "") + (f'<p class="meta">{meta}</p>' if meta else "") + '</div></div>'
def sidebar(cur=None):
    more = "".join(f'<li><a href="/articles/{a_[0]}/">{html.escape(a_[1])}</a></li>' for a_ in ARTICLES if a_[0]!=cur)[:6000]
    return f'''<aside class="side"><div class="box"><img class="me" src="/images/brand/naddy-gym.jpg" alt="Nadeem" loading="lazy"><b class="t">About Nadeem</b>Corporate by day, fitness addict for life. I lost 20 kg in 6 months and test everything on my own body first. <a href="/about/">More about me</a></div>
<div class="box"><b class="t">My picks</b>The products I actually use, with a short note on why. <a href="/shop/">See the shop</a></div>
<div class="box"><b class="t">More articles</b><ul>{more}</ul></div></aside>'''
SKIPH=("Sources","Recap","Pick one","One last thing","The short version","Honest limits","A bonus tip","Guardrails")
def enrich(slug, title, body):
    import re as _re
    heads=_re.findall(r"<h2>([^<]*)</h2>", body)
    if len(heads)<2: return body, ""
    n=[0]
    def sub(m):
        h=m.group(1); i=len(_re.findall(r"<h2", body[:m.start()]))
        out=f'<h2 id="s{i+1}">{h}</h2>'
        import os as _os
        if h.strip() in SKIPH or n[0]>=5: return out
        n[0]+=1
        fn=f"/images/topics/{slug}-{n[0]}.jpg"
        if not _os.path.exists("."+fn): return out
        alt=html.escape(h.strip()+" ("+title+")")
        return out+f'<figure class="afig"><img src="{fn}" alt="{alt}" loading="lazy" width="1200" height="800"></figure>'
    body=_re.sub(r"<h2>([^<]*)</h2>", sub, body)
    toc='<div class="intoc"><div class="th">In this article</div><ol>'+"".join(f'<li><a href="#s{i+1}">{html.escape(h)}</a></li>' for i,h in enumerate(heads) if h.strip() not in SKIPH)+'</ol></div>'
    return body, toc

def article(slug, title, desc, date, body, tagline, cat="Fitness"):
    path = f"/articles/{slug}/"
    body, toc = enrich(slug, title, body)
    hero = f'<figure class="afig phero"><img src="{COVERS[slug]}" alt="{html.escape(title)}" width="1200" height="800" style="object-position:{COVPOS.get(slug,'center')}"></figure>' if slug in COVERS else ""
    ARTICLES.append((slug, title, tagline, date, cat))
    inner = pagehead(cat, title, "", f"By Nadeem &middot; {date_h(date)}") + f"""<div class="artgrid"><article class="read" style="margin:0;max-width:760px">
<div class="box" style="margin-top:0"><b class="t">Quick note</b>This is general information from my own research and experience, not medical advice. Talk to your doctor before changing your diet, starting a supplement or a new exercise plan, especially if you have a health condition or take medicines.</div>
{hero}{toc}{body}
<div class="box"><b class="t">Disclosure</b>Some links on this site go to Amazon. As an Amazon Associate I earn from qualifying purchases, at no extra cost to you. I only list products I would take myself. <a href="/disclosure/">More here</a>.</div>
<p><a class="btn o" href="/articles/">More articles</a> <a class="btn" href="/shop/">See my picks</a></p></article>@@SIDE@@</div>"""
    ARTPAGES.append((path, title + " | Naddys Studio", desc, inner, date, slug))
ARTPAGES = []

def date_h(d):
    import datetime; return datetime.date.fromisoformat(d).strftime("%-d %B %Y")

# ---------- ARTICLE 1 ----------
article("magnesium-for-sleep-and-recovery",
 "Magnesium for Sleep and Recovery: What It Does and How to Choose One",
 "A plain-English look at magnesium for sleep and muscle recovery: what the research suggests, which forms exist, and how to pick a supplement without wasting money.",
 "2026-11-21", """
<p class="lead">If you train hard, sit at a desk all day and still wake up feeling flat, magnesium is one of the cheapest things worth understanding. Here is what it actually does, what the research does and does not say, and how I choose one.</p>
<h2>What magnesium does in your body</h2>
<p>Magnesium is a mineral involved in hundreds of reactions in the body. That includes how muscles contract and relax, how nerves signal, and how your body makes energy. Hard training, sweat and a rushed diet can leave you on the lower side, and a lot of people simply do not eat much of it.</p>
<h2>Magnesium and sleep: what the research suggests</h2>
<p>Some small studies, mostly in older adults or people with low intake, found that magnesium supplements helped people fall asleep a bit faster or sleep slightly better. The results are mixed and the effect is modest. It is not a sleeping pill and it will not fix a bad routine. Think of it as one small helper, not a cure.</p>
<h2>Magnesium and recovery</h2>
<p>Because magnesium is part of normal muscle function, getting enough supports recovery and helps with occasional cramps in people who were short on it. If your intake is already fine, extra may not do much. That is why I look at food first.</p>
<h2>Food first</h2>
<p>Pumpkin seeds, almonds, cashews, spinach, beans and whole grains are good sources. If your plate rarely has any of these, start there. A supplement fills a gap, it does not replace a decent diet.</p>
<h2>Which form should you pick?</h2>
<ul>
<li><b>Magnesium glycinate (bisglycinate):</b> gentle on the stomach, the form most people choose for evening use. This is what I take.</li>
<li><b>Magnesium citrate:</b> well absorbed, but can loosen the stomach in some people.</li>
<li><b>Magnesium oxide:</b> cheap and common, but poorly absorbed and the most likely to upset the stomach.</li>
</ul>
<h2>How I choose and take it</h2>
<ul>
<li>Check the label for the actual elemental magnesium per serving, not just the big number on the front.</li>
<li>Pick a brand that shows clear ingredients and lab testing. Fake and diluted supplements are a real problem online, so I buy only from the brand's official store on Amazon.</li>
<li>Start with the dose on the label and take it in the evening, with or after food.</li>
<li>Give it two to three weeks before judging. If your stomach complains, lower the dose or try another form.</li>
</ul>
<h2>Who should check with a doctor first</h2>
<p>If you have kidney problems, a heart condition, or you take regular medicines (including some antibiotics and blood pressure tablets), ask your doctor before starting magnesium. Too much can cause loose stools and other problems.</p>
<div class="box" id="my-pick"><b class="t">The one I use</b>I take a magnesium bisglycinate supplement in the evening. You can see it with my other picks on the shop page: <a href="/shop/#magnesium">my magnesium pick</a>.</div>
<h2>The short version</h2>
<p>Eat magnesium-rich food first. If you still want a supplement, choose a gentle form like glycinate, check the label, give it a few weeks, and keep your expectations realistic. Good sleep still comes from the basics: a regular bedtime, a dark room, and no phone in your face.</p>
""", "What it does for sleep and recovery, which form to pick, and what the research really says.", "Supplements")

# ---------- ARTICLE 2 ----------
article("how-to-choose-a-whey-protein",
 "How to Choose a Whey Protein (Without Getting Fooled)",
 "Whey concentrate, isolate or blend? A simple guide to reading a whey protein label, spotting weak products and choosing one that suits your stomach and budget.",
 "2026-11-21", """
<p class="lead">Walk into any supplement aisle and every tub claims to be the best. Most of the difference comes down to four things on the label. Here is how I check them.</p>
<h2>First: do you even need whey?</h2>
<p>Whey is just a convenient protein source. If your meals already hit your protein target, you do not need it. It earns its place when food falls short, like busy workdays or after training.</p>
<h2>Concentrate vs isolate vs blend</h2>
<ul>
<li><b>Concentrate:</b> the most common and usually cheapest. It has a little more lactose and fat, so it can bother sensitive stomachs.</li>
<li><b>Isolate:</b> filtered further, so it is lower in lactose and often lighter on the stomach. Costs more per tub.</li>
<li><b>Blend:</b> a mix. Check the order of ingredients: whey protein should come first.</li>
</ul>
<h2>The four label checks</h2>
<h3>1. Protein per scoop</h3>
<p>Divide the grams of protein by the scoop size. Around 24 to 27 g protein in a 30 to 33 g scoop is a healthy range. Much lower means more filler.</p>
<h3>2. The ingredient list</h3>
<p>Whey protein should be the first ingredient. Be careful with long lists of thickeners, sweeteners and "proprietary blends" that hide what is actually inside.</p>
<h3>3. Third-party testing</h3>
<p>Look for lab test reports or authenticity details on the brand's page. Reports are the simplest way to see that the protein number on the tub is real.</p>
<h3>4. Real seller, real batch</h3>
<p>Fake tubs are a genuine problem online. Buy from the brand's official store or a seller Amazon itself lists as authorised, check the seal and the batch and expiry details when it arrives.</p>
<h2>Price per gram of protein</h2>
<p>The cheapest tub is not always the cheapest protein. Divide the price by total grams of protein in the tub. That one number makes brands easy to compare.</p>
<h2>If whey upsets your stomach</h2>
<p>Try an isolate, mix with water instead of milk, and start with a half scoop. If it still bothers you, a lactose-free option or food protein is fine too.</p>
<div class="box"><b class="t">What I use</b>I have listed the whey options I trust, with a short note on why, on my shop page: <a href="/shop/">see my protein picks</a>.</div>
<h2>The short version</h2>
<p>Pick a whey where protein is first on the label, the protein per scoop is solid, the brand shows testing, and you buy from a real seller. Match isolate or concentrate to your stomach and budget, then stop overthinking it and train.</p>
""", "Concentrate, isolate or blend? Four label checks that matter, and how to avoid fake tubs.", "Supplements")

from articles_data import MORE
for _a in MORE:
    if _a.get('draft'): continue
    article(_a["slug"],_a["title"],_a["desc"],_a["date"],_a["body"],_a["tagline"],_a.get("cat","Fitness"))
# flush article pages (sidebar needs the full list)
for (path,title,desc,inner,date,slug) in ARTPAGES:
    page(path, title, desc, inner.replace("@@SIDE@@", sidebar(slug)), active="Articles", article=date)
ARTICLES.sort(key=lambda a_: a_[3], reverse=True)
def card(s_,t,g,d,cat):
    cv = f'<div class="cv" style="background-image:url({COVERS[s_]});background-position:{COVPOS.get(s_,"center")}"></div>' if s_ in COVERS else f'<div class="cv g">{html.escape(cat)}</div>'
    return f'<a class="c" data-cat="{html.escape(cat)}" href="/articles/{s_}/">{cv}<div class="cb"><span class="tag">{html.escape(cat)} &middot; {date_h(d)}</span><b>{html.escape(t)}</b><span class="d">{html.escape(g)}</span></div></a>'
cards = "".join(card(*a_) for a_ in ARTICLES)
cats = sorted({a_[4] for a_ in ARTICLES})
chips = '<button class="chipb on" data-c="All">All</button>' + "".join(f'<button class="chipb" data-c="{html.escape(c)}">{html.escape(c)}</button>' for c in cats)
page("/articles/", "Fitness Articles | Naddys Studio",
 "Simple, research-backed fitness articles on nutrition, training, sleep and supplements. New articles every week.",
 pagehead("Articles","Simple, science-backed fitness","New articles every week. No hype, no fake promises.") + f'''<div style="padding:26px 0"><div class="chipsrow" id="ch">{chips}</div><div class="cards three" id="cl">{cards}</div></div>
<script>document.querySelectorAll("#ch .chipb").forEach(function(b){{b.onclick=function(){{document.querySelectorAll("#ch .chipb").forEach(function(x){{x.classList.toggle("on",x===b)}});document.querySelectorAll("#cl .c").forEach(function(c){{c.style.display=(b.dataset.c=="All"||c.dataset.cat==b.dataset.c)?"":"none"}})}}}});</script>''', active="Articles")

home_cards = "".join(card(*a_) for a_ in ARTICLES[:3])
# ---------- HOME ----------
FOLLOW = f"""<div class="band deep"><div class="bi"><h2 style="text-align:center">Learn with me, every day and every week</h2><p class="mut" style="text-align:center;max-width:60ch;margin:0 auto 22px">The articles here go deeper. For a steady stream of evidence-based guidance, follow me on both platforms.</p>
<div class="follow"><div class="fcol"><span class="fk">Instagram</span><h3>Daily science-backed tips</h3><p>A short, practical fitness or nutrition tip every day, grounded in published research and explained in under a minute.</p><a class="btn" href="{IG}" rel="noopener">Follow on Instagram</a></div>
<div class="fcol"><span class="fk">YouTube</span><h3>Weekly in-depth videos</h3><p>Several long-form videos every week that unpack the research behind training, nutrition and fat loss, with a clear plan you can apply.</p><a class="btn" href="{YT}" rel="noopener">Subscribe on YouTube</a></div></div></div></div>"""

page("/", "Naddys Studio | Science-backed fitness, made simple",
 "Science-backed fitness, made simple. Articles on training, nutrition and supplements, plus the products I actually use.",
 f"""<section class="fb"><div class="ph"><img src="/images/brand/naddy-gym.jpg" alt="Nadeem in the gym" width="1080" height="1910"></div>
<div class="in"><div class="tx"><p class="eyebrow">Naddys Studio</p>
<h1>Science-backed fitness, <em>made simple</em></h1>
<p class="sub"><b>Hi, I am Nadeem.</b> Corporate by day, fitness addict for life. I lost 20 kg in 6 months and built a six-pack twice, all while working a full-time desk job.</p>
<p class="sub2">No magic and no hype. I read the research, test it on my own body, and share only what works for busy people. Here you will find simple guides on training, food and supplements, plus the products I actually use.</p>
<p class="sub3"><b>New content on a steady schedule.</b> Follow me on <a href="{IG}" rel="noopener">Instagram</a> for a science-backed tip every day, and subscribe on <a href="{YT}" rel="noopener">YouTube</a> for in-depth videos every week.</p>
<p><a class="btn" href="/articles/">Start reading</a><a class="btn o" href="/shop/">See my picks</a></p></div></div></section>
<div class="band blue"><div class="bi"><div class="stats"><div><b>20 kg</b><span>lost in 6 months</span></div><div><b>2x</b><span>six-pack built</span></div><div><b>9 to 5</b><span>desk job, no excuses</span></div></div></div></div>
<div class="band alt"><div class="bi"><h2>Latest articles</h2><div class="cards three">{cards[:0]}{home_cards}</div>
<p><a class="btn o" href="/articles/">All articles</a></p></div></div>
<div class="band"><div class="bi"><section class="abouthero" style="padding:0"><img src="/images/brand/naddy-kitchen.jpg" alt="Nadeem in the kitchen" loading="lazy" width="440" height="584"><div><p class="eyebrow">My story</p><h2 style="margin-top:0">No shortcuts. Just what works.</h2><p class="lead">I test everything on my own body first. If it does not work for a busy person, I will not tell you to do it.</p><div class="box"><b class="t">Why trust this site</b>I only recommend brands I have checked for credibility and screened for fakes, and only what I am willing to take myself.</div><a class="btn" href="/about/">Read my story</a></div></section></div></div>
{FOLLOW}
<script>if(location.hash){{location.replace("/shop/"+location.hash)}}</script>""", active="Home")

# ---------- ABOUT ----------
page("/about/", "About Nadeem | Naddys Studio",
 "Corporate by day, fitness addict for life. How I lost 20 kg in 6 months and why I share simple, science-backed fitness.",
 f"""<section class="abouthero" style="padding:44px 0 10px"><img src="/images/brand/naddy-gym.jpg" alt="Nadeem in the gym" width="540" height="955"><div><p class="eyebrow">About me</p><h1 style="margin-top:0;font-family:Anton,Impact,sans-serif;font-weight:400;text-transform:uppercase;font-size:56px;letter-spacing:.5px">Hi, I am Nadeem.</h1>
<p class="lead">Corporate by day, fitness addict for life.</p>
<p>I lost 20 kg in 6 months and have built a six-pack twice. Doing it with a full-time desk job taught me that most fitness advice is either too complicated or too good to be true.</p>
<p><a class="btn" href="/articles/">Read my articles</a><a class="btn o" href="/shop/">See my picks</a></p></div></section>
<div class="artgrid"><div style="max-width:760px">
<h2 style="margin-top:10px">What this site is</h2>
<p>A simple place for fitness information I would give a friend: what the research says, what I do myself, and the few products I trust. I share a short science-backed tip every day on <a href="{IG}">Instagram</a>, in-depth videos every week on <a href="{YT}">YouTube</a>, and the longer versions here as articles.</p>
<h2>How I choose products</h2>
<p>I test every product on my own body first. I check the brand, look for fakes, and recommend only what I am willing to take myself. Some links go to Amazon and I earn a small commission if you buy, at no extra cost to you. <a href="/disclosure/">Read the full disclosure</a>.</p></div>
<aside class="side"><div class="box"><b class="t">Find me online</b><a href="{IG}">Instagram @naddys_studio</a><br><a href="{YT}">YouTube @Naddys_Studio</a><br><a href="/contact/">Contact me</a></div></aside></div>
{FOLLOW}""", active="About")

# ---------- LEGAL ----------
page("/disclosure/", "Disclosure | Naddys Studio", "How this site earns money and how I choose what to recommend.",
 """<h1>Disclosure</h1>
<p>As an Amazon Associate I earn from qualifying purchases.</p>
<p>Some links on this site go to Amazon. If you buy through them, I may earn a small commission at no extra cost to you. This helps keep the site and my content going.</p>
<p>It never changes what I recommend. I only list products I am willing to use myself, and I say so when I have concerns.</p>
<p>The information here is general and is not medical advice. Check with your doctor before starting any supplement or new exercise plan.</p>""")
page("/privacy/", "Privacy | Naddys Studio", "What data this site collects and how it is used.",
 """<h1>Privacy</h1>
<p>This site does not ask you to create an account and does not collect your name or email.</p>
<p>It may use basic, privacy-friendly traffic counts (page views, not personal profiles) to see which articles are useful. When you click a link to Amazon, Amazon's own policies apply on their site and they may use cookies to credit the referral.</p>
<p>If you message me through Instagram or email (naddy.mgt@gmail.com), I use your message only to reply to you.</p>""")
page("/contact/", "Contact | Naddys Studio", "How to reach Naddys Studio: Instagram DM or email.",
 f"""<p class="eyebrow" style="margin-top:34px">Contact</p><h1 style="margin-top:0">Get in touch</h1>
<p class="lead">Message me on Instagram or send me an email. I read everything and reply when I can.</p>
<div class="cards two"><a class="c" href="{IG}"><div class="cb"><span class="tag">Fastest</span><b>Instagram DM</b><span class="d">@naddys_studio</span></div></a>
<a class="c" href="mailto:naddy.mgt@gmail.com"><div class="cb"><span class="tag">Email</span><b>naddy.mgt@gmail.com</b><span class="d">For longer questions</span></div></a></div>
<p class="mut">You can also leave a comment on my <a href="{YT}">YouTube</a> videos.</p>""")

# ---------- SHOP ----------
SHOPJS = """<script>
const ICON={Protein:"💪",Supplements:"💊","Fitness accessories":"🏋️"};let all=[],cat="All";
const $=id=>document.getElementById(id);
function esc(s){return String(s||"").replace(/[&<>"]/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;"}[c]))}
function render(){const q=$("q").value.toLowerCase();
 const list=all.filter(p=>(cat=="All"||p.category==cat)&&((p.headline||"")+" "+p.title+" "+p.note).toLowerCase().includes(q));
 $("grid").innerHTML=list.length?list.map(p=>`<div class="pcard" id="${esc(p.id||p.title.toLowerCase().replace(/[^a-z0-9]+/g,"-").replace(/^-|-$/g,""))}"><div class="img" style="${p.image?`background-image:url('/${esc(p.image)}')`:""}">${p.image?"":ICON[p.category]||"🛒"}</div><div class="b"><span class="tag">${esc(p.category)}</span><h3>${esc(p.headline||p.title)}</h3>${p.headline?`<p class="mut" style="font-size:13px;margin:-4px 0 8px">${esc(p.title)}</p>`:""}<p>${esc(p.note)}</p><a class="btn" href="${esc(p.url)}" target="_blank" rel="noopener sponsored">Buy on Amazon</a></div></div>`).join(""):`<p class="mut">No products yet. Check back soon!</p>`;}
function chips(){const cs=["All",...new Set(all.map(p=>p.category))];
 $("chips").innerHTML=cs.map(c=>`<button class="chipb ${c==cat?"on":""}" data-c="${c}">${c}</button>`).join("");
 document.querySelectorAll("#chips .chipb").forEach(b=>b.onclick=()=>{cat=b.dataset.c;chips();render()})}
$("q").oninput=render;
fetch("/products.json").then(r=>r.json()).then(d=>{
 all=d.products.filter(p=>p.enabled&&p.url&&p.url.startsWith("http"));
 if(new URLSearchParams(location.search).has("preview"))all=d.products;
 chips();render();const k=location.hash.slice(1);if(k){const e=document.getElementById(k);if(e){e.classList.add("hl");e.scrollIntoView({block:"center"})}}}).catch(()=>{$("grid").innerHTML='<p class="mut">Loading failed.</p>'});
</script>"""
page("/shop/", "My Fitness Picks | Naddys Studio Shop", "Fitness products I actually use, tested on my own body first. Protein, supplements and gym gear.",
 pagehead("Shop","My fitness picks","Products I actually use, tested on my own body first.") + """<div style="padding:26px 0"><div class="box" style="margin-top:0"><b class="t">Why you can trust these picks</b>I test every product on my own body first. After years of self-testing and research, I only recommend brands I have checked for credibility and screened for fakes, and only what I am willing to take myself.</div>
<input class="searchi" id="q" type="search" placeholder="Search products..." aria-label="Search"><div class="chipsrow" id="chips"></div><div class="shopgrid" id="grid"></div></div>""" + SHOPJS, active="Shop")

# ---------- sitemap / robots ----------
urls = ["/", "/articles/", "/shop/", "/about/", "/disclosure/", "/privacy/", "/contact/"] + [f"/articles/{s}/" for s,_,_,_,_ in ARTICLES]
open(os.path.join(ROOT, "sitemap.xml"), "w").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(f"<url><loc>{SITE}{u}</loc></url>\n" for u in urls) + "</urlset>\n")
open(os.path.join(ROOT, "robots.txt"), "w").write(f"User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n")
print("built", len(urls), "urls")
