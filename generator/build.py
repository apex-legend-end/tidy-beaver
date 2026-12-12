#!/usr/bin/env python3
"""Tidy Beaver Fencing static site generator. Output: /home/claude/tb/site"""
import os, shutil, hashlib, html, json

ROOT = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(ROOT, 'src')
SITE = os.environ.get('TB_SITE') or os.path.join(ROOT, 'site')

# ---------- facts (all from the company's own site) ----------
NAME = 'Tidy Beaver Fencing'
PHONE = '425-995-1844'
PHONE_TEL = '+14259951844'
EMAIL = 'tidybeaverfencing@gmail.com'
LICENSE = 'TIDYBBL769QG'
UBI = '605620607'
REDMOND = ('15352 NE 96th Pl', 'Redmond, WA 98052')
WOODINVILLE = ('19628 144th Ave NE #D', 'Woodinville, WA 98072')
LNI = 'https://secure.lni.wa.gov/verify/'
GOOGLE = 'https://www.google.com/maps/search/?api=1&query=Tidy+Beaver+Fencing+Redmond+WA'
YELP = 'https://www.yelp.com/search?find_desc=Tidy+Beaver+Fencing&find_loc=Redmond%2C+WA'
# One offer strip on the home page. Set 'end' to 'YYYY-MM-DD' and it hides itself after that day.
# Set OFFER = None to remove it completely.
OFFER = {'big': '15% off', 'label': 'New Year offer', 'text': 'Save 15% on a qualifying fence installation. Ask us to confirm that your project qualifies.', 'end': '2027-01-05', 'end_text': 'Offer ends January 5'}

NAV = [('Services', 'services/'), ('Our work', 'work/'), ('Reviews', 'reviews/'),
       ('Financing', 'financing/'), ('Warranty', 'warranty/'), ('FAQ', 'faq/')]

ICON_PHONE = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2z"/></svg>'
ICON_ARROW = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>'

def h(s):
    return html.escape(s, quote=True)

def digest(path):
    with open(os.path.join(SRC, path), 'rb') as f:
        return hashlib.sha1(f.read()).hexdigest()[:8]

CSS_V = digest('css/style.css')
JS_V = digest('js/main.js')

# ---------- services ----------
SERVICES = [
    dict(slug='wood', name='Wood fences', short='Cedar privacy and picket fences, built straight and level.',
         img='wood.webp', alt='Cedar privacy fence along a yard',
         lede='Cedar privacy fences and picket styles, built by our own crew.',
         points=['Privacy fences, picket fences and custom heights',
                 'Gates built to match your fence',
                 'Post-on-pipe construction as an upgrade, with a 25-year warranty',
                 'Staining and restoration for fences you already have'],
         body=['A wood fence gives you privacy, a warm look and a lot of choice in height and style. We walk your yard with you, talk through the layout and show real material samples, so you pick from what you can actually hold.',
               'Standard fences carry a 10-year warranty. The post-on-pipe upgrade carries 25 years.'],
         warranty='10 years standard, 25 years with post-on-pipe'),
    dict(slug='vinyl', name='Vinyl fences', short='Low-maintenance privacy and rail styles.',
         img='vinyl.webp', alt='Light gray vinyl privacy fence with a lattice top',
         lede='A vinyl fence that keeps its look without staining or painting.',
         points=['Privacy panels and open-top styles',
                 'No painting or staining',
                 'Gates that match the fence',
                 'Limited lifetime warranty'],
         body=['Vinyl is a good fit if you want a clean look and less upkeep. We help you pick the style and height, then build it and leave the yard tidy.'],
         warranty='Limited lifetime'),
    dict(slug='chain-link', name='Chain link fences', short='A durable, open boundary for yards, pets and more.',
         img='chain.webp', alt='Black chain link fence beside a gravel path',
         lede='A strong, open fence for yards, pets and property lines.',
         points=['Open view with a secure boundary',
                 'Black and standard finishes',
                 'Walk gates and wider gates',
                 'Limited lifetime warranty'],
         body=['Chain link is the practical choice for keeping pets in, marking a property line or fencing a larger area. It is quick to install and holds up well.'],
         warranty='Limited lifetime'),
    dict(slug='metal', name='Metal fences', short='Ornamental metal fencing with a lifetime post warranty.',
         img='metal.webp', alt='Black ornamental metal fence along a lawn',
         lede='Ornamental metal fencing that looks sharp and lasts.',
         points=['Black ornamental styles with an open view',
                 'Matching walk gates and driveway gates',
                 'Lifetime warranty on metal posts',
                 'Limited lifetime warranty on the fence'],
         body=['Metal fencing keeps your view open and gives the property a finished edge. It works well for front yards, pools and boundaries.'],
         warranty='Lifetime on metal posts, limited lifetime on the fence'),
    dict(slug='gates', name='Gates', short='Walk gates, wider gates and driveway gates.',
         img='materials.webp', alt='Cedar privacy fence with a metal-framed gate and flower bed',
         lede='Walk gates and driveway gates, planned with your fence layout.',
         points=['Walk gates in wood, vinyl, chain link or metal',
                 'Double gates for wider openings',
                 'Driveway and sliding gates',
                 'Framed to stay square'],
         body=['A gate is part of the fence plan from day one. We mark the openings with you before we build, so each gate lands where you will actually use it.',
               'Ask about wider gates and driveway gates when we visit.'],
         warranty='Ask us when you get your estimate'),
    dict(slug='repair', name='Repair and storm damage', short='Post repair, storm damage, staining and restoration.',
         img=None, alt='',
         lede='Fix a leaning fence, a storm-damaged section or tired wood.',
         points=['Fence repair and post repair',
                 'Storm damage repair',
                 'Staining and restoration',
                 'Dog fences and deer and garden fences'],
         body=['If a fence is leaning, rotting or took a hit in a storm, call us. We look at it, tell you plainly whether it needs a repair or a replacement, and give you a free estimate either way.'],
         warranty='Ask us when you get your estimate'),
]

# ---------- page shell ----------
def rel(depth, target=''):
    return '../' * depth + target

def head(title, desc, depth, extra=''):
    p = rel(depth)
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{h(title)}</title>
<meta name="description" content="{h(desc)}">
<meta name="robots" content="noindex,nofollow">
<meta name="theme-color" content="#2b1b12">
<meta property="og:title" content="{h(title)}">
<meta property="og:description" content="{h(desc)}">
<meta property="og:type" content="website">
<link rel="icon" type="image/png" href="{p}assets/img/favicon.png">
<link rel="apple-touch-icon" href="{p}assets/img/apple-touch-icon.png">
<link rel="preload" href="{p}assets/fonts/BarlowCondensed-ExtraBold.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="{p}assets/fonts/SourceSans3-var.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{p}assets/css/style.css?v={CSS_V}">
{extra}</head>
'''

def header(depth, current=''):
    p = rel(depth)
    links = ''.join(
        f'<a href="{p}{href}"' + (' aria-current="page"' if current == href else '') + f'>{label}</a>'
        for label, href in NAV)
    dlinks = ''.join(f'<a class="l" href="{p}{href}">{label}</a>' for label, href in NAV)
    return f'''<body>
<a class="skip" href="#main">Skip to content</a>
<header class="hdr">
 <div class="wrap">
  <a class="logo" href="{p}" aria-label="{NAME}, home"><img src="{p}assets/img/logo.webp" width="76" height="88" alt="Tidy Beaver Custom Fences"></a>
  <nav class="nav" aria-label="Main">{links}</nav>
  <div class="acts">
   <a class="btn line call" href="tel:{PHONE_TEL}" aria-label="Call {PHONE}">{ICON_PHONE}<span>{PHONE}</span></a>
   <a class="btn" href="{p}estimate/">Free estimate</a>
   <button class="menu-btn" type="button" aria-expanded="false" aria-controls="drawer" aria-label="Open menu"><i></i><i></i><i></i></button>
  </div>
 </div>
</header>
<div class="drawer" id="drawer" inert>
 <nav aria-label="Menu">{dlinks}<a class="l" href="{p}estimate/">Free estimate</a></nav>
 <p>Call or text anytime: <a href="tel:{PHONE_TEL}"><b>{PHONE}</b></a></p>
</div>
<main id="main">
'''

def footer(depth):
    p = rel(depth)
    svc = ''.join(f'<li><a href="{p}services/{s["slug"]}/">{s["name"]}</a></li>' for s in SERVICES)
    return f'''</main>
<footer class="ftr dark">
 <div class="wrap">
  <div class="grid">
   <div class="brand">
    <img src="{p}assets/img/logo.webp" width="120" height="139" alt="Tidy Beaver Custom Fences" loading="lazy">
    <p>Family-owned fence company serving the Seattle area from Redmond and Woodinville.</p>
   </div>
   <div>
    <h3>Services</h3>
    <ul>{svc}</ul>
   </div>
   <div>
    <h3>Company</h3>
    <ul>
     <li><a href="{p}work/">Our work</a></li>
     <li><a href="{p}reviews/">Reviews</a></li>
     <li><a href="{p}financing/">Financing</a></li>
     <li><a href="{p}warranty/">Warranty</a></li>
     <li><a href="{p}faq/">FAQ</a></li>
     <li><a href="{p}estimate/">Free estimate</a></li>
     <li><a href="{p}privacy/">Privacy</a></li>
    </ul>
   </div>
   <div>
    <h3>Contact</h3>
    <ul>
     <li><a href="tel:{PHONE_TEL}"><b>{PHONE}</b></a><br>Calls accepted 24/7</li>
     <li><a href="mailto:{EMAIL}">{EMAIL}</a></li>
     <li>{REDMOND[0]}<br>{REDMOND[1]}</li>
     <li>{WOODINVILLE[0]}<br>{WOODINVILLE[1]}</li>
    </ul>
   </div>
  </div>
  <small>Washington registered contractor {LICENSE} (UBI {UBI}). <a href="{LNI}" rel="noopener" target="_blank">Check it with the state</a>. &copy; {NAME}.</small>
 </div>
</footer>
<script src="{p}assets/js/main.js?v={JS_V}" defer></script>
</body>
</html>
'''

def write(path, content):
    full = os.path.join(SITE, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, 'w', encoding='utf-8') as f:
        f.write(content)

def page_head(depth, title_h1, lede, crumbs):
    p = rel(depth)
    cr = ' / '.join(f'<a href="{p}{href}">{label}</a>' for label, href in crumbs[:-1])
    cr = (cr + ' / ' if cr else '') + h(crumbs[-1][0])
    return f'''<section class="ph">
 <div class="wrap">
  <p class="crumbs"><a href="{p}">Home</a> / {cr}</p>
  <h1>{title_h1}</h1>
  <p>{lede}</p>
 </div>
 <div class="pk" aria-hidden="true"></div>
</section>
'''

def cta_block(depth, title='Ready for a straight fence?', text='Tell us what you have in mind. The site visit and estimate are free.'):
    p = rel(depth)
    return f'''<div class="forest" aria-hidden="true"><i class="sun"></i><i class="pl l1"></i><i class="pl l2"></i><i class="pl l3"></i></div>
<section class="sec dark cta">
 <div class="wrap">
  <img src="{p}assets/img/mascot.webp" width="249" height="300" alt="The Tidy Beaver mascot carrying a board" loading="lazy">
  <div>
   <h2>{title}</h2>
   <p class="intro">{text}</p>
   <div class="btns"><a class="btn" href="{p}estimate/">Free estimate {ICON_ARROW}</a><a class="btn line" href="tel:{PHONE_TEL}">{ICON_PHONE} {PHONE}</a></div>
  </div>
 </div>
</section>
'''

HOLLY = '<svg class="holly" viewBox="0 0 90 70" aria-hidden="true"><path d="M6 44C14 22 34 14 54 22 40 26 28 36 6 44Z" fill="#1f5a3e"/><path d="M14 58C20 36 42 26 62 36 46 38 34 50 14 58Z" fill="#2a7050"/><path d="M40 12C54 4 72 10 80 24 64 18 52 20 40 12Z" fill="#1f5a3e"/><circle cx="52" cy="30" r="7" fill="#c62f24"/><circle cx="40" cy="40" r="6" fill="#a8231a"/><circle cx="62" cy="40" r="6" fill="#c62f24"/><circle cx="50" cy="28" r="2" fill="#fff" fill-opacity=".5"/></svg>'
BOW = '<svg class="bow" viewBox="0 0 150 84" aria-hidden="true"><path d="M75 44C52 10 14 6 10 28 8 48 44 54 75 44Z" fill="#e8bf5c" stroke="#a8791f" stroke-width="3"/><path d="M75 44C98 10 136 6 140 28 142 48 106 54 75 44Z" fill="#e8bf5c" stroke="#a8791f" stroke-width="3"/><path d="M75 44C60 52 40 70 30 80L52 80 75 52Z" fill="#d9a441" stroke="#a8791f" stroke-width="3"/><path d="M75 44C90 52 110 70 120 80L98 80 75 52Z" fill="#d9a441" stroke="#a8791f" stroke-width="3"/><path d="M30 26C42 22 56 30 66 40M120 26C108 22 94 30 84 40" stroke="#a8791f" stroke-width="2.5" fill="none"/><rect x="62" y="30" width="26" height="24" rx="7" fill="#f2cf74" stroke="#a8791f" stroke-width="3"/></svg>'

# ---------- pages ----------
def home():
    d = 0
    vid = ''
    if os.path.exists(os.path.join(SRC, 'video', 'hero.mp4')):
        vid = ('<video class="hv" autoplay muted loop playsinline preload="auto" poster="assets/img/hero-poster.jpg" aria-hidden="true" tabindex="-1">'
               '<source src="assets/video/hero.webm" type="video/webm"><source src="assets/video/hero.mp4" type="video/mp4"></video>')
    tiles = ''
    for s in SERVICES:
        if s['img']:
            tiles += f'''<a class="tile" href="services/{s['slug']}/"><img class="p" src="assets/img/{s['img']}" alt="{h(s['alt'])}" width="800" height="600" loading="lazy"><span class="t"><h3>{s['name']}</h3><p>{s['short']}</p></span></a>'''
        else:
            tiles += f'''<a class="tile red" href="services/{s['slug']}/"><img class="m" src="assets/img/mascot.webp" width="249" height="300" alt="" loading="lazy"><span class="t"><h3>{s['name']}</h3><p>{s['short']}</p></span></a>'''
    mid = ''
    if OFFER:
        num = OFFER['big'].split()[0]
        end = f' data-end="{OFFER["end"]}"' if OFFER.get('end') else ''
        endt = f'<p class="ends"><strong>{OFFER["end_text"]}</strong><span data-left></span></p>' if OFFER.get('end_text') else ''
        mid = f'''<article class="deal d-off"{end}>{BOW}<div class="tag"><p class="ribbon">{OFFER['label']}</p><div class="big"><b>{num}</b><span>off</span></div><p class="body">{OFFER['text']}</p>{endt}<p class="sign">With love, Tidy Beaver</p></div><a class="btn cream" href="estimate/">Get {num} off {ICON_ARROW}</a></article>'''
    offer = f'''<section class="deals" aria-label="Estimate, offer and financing"><div class="wrap grid{'' if OFFER else ' no-offer'}">
<article class="deal d-est">{HOLLY}<span class="stamp">5 quick<br>steps</span><p class="kick">Plan your project online</p><h3>Free fence estimate</h3><ul class="trio"><li>Need</li><li>Material</li><li>Length</li></ul><p class="body">Answer a few quick questions and we will follow up with your free estimate.</p><a class="btn" href="estimate/">Start my estimate {ICON_ARROW}</a></article>
{mid}
<article class="deal d-fin">{HOLLY}<span class="stamp">0%<br>APR</span><p class="kick">Upgrade today with</p><h3>Flexible financing</h3><p class="via">Financing through Wisetack</p><ul class="checks"><li>12 months of financing</li><li>For qualifying customers</li><li>Subject to credit approval</li></ul><a class="btn light" href="financing/">Explore financing options {ICON_ARROW}</a></article>
</div></section>'''
    ld = json.dumps({
        '@context': 'https://schema.org', '@type': 'HomeAndConstructionBusiness', 'name': NAME,
        'telephone': PHONE_TEL, 'email': EMAIL, 'url': 'https://tidybeaverfencing.com/',
        'address': [
            {'@type': 'PostalAddress', 'streetAddress': REDMOND[0], 'addressLocality': 'Redmond', 'addressRegion': 'WA', 'postalCode': '98052'},
            {'@type': 'PostalAddress', 'streetAddress': WOODINVILLE[0], 'addressLocality': 'Woodinville', 'addressRegion': 'WA', 'postalCode': '98072'}],
        'areaServed': 'Seattle, WA'})
    out = head(f'{NAME} | Seattle fence company', 'Family-owned Seattle-area fence company. Wood, vinyl, chain link and metal fences and gates, built straight and left tidy. Free site visit and estimate.', d,
               f'<script type="application/ld+json">{ld}</script>\n')
    out += header(d)
    out += f'''<section class="hero dark">
 {vid}
 <div class="sunfx" aria-hidden="true"><i class="glow"></i><i class="core"></i><i class="rays r1"></i><i class="rays r2"></i><i class="fl" style="--t:13;--z:46px;--a:0.16"></i><i class="fl ring" style="--t:22;--z:120px;--a:0.09"></i><i class="fl" style="--t:31;--z:64px;--a:0.14"></i><i class="fl ring" style="--t:43;--z:150px;--a:0.07"></i><i class="fl" style="--t:54;--z:52px;--a:0.12"></i><i class="fl ring" style="--t:68;--z:96px;--a:0.08"></i></div>
 <div class="mistfx" aria-hidden="true"><i class="mist m1"></i><i class="mist m2"></i></div>
 <div class="motefx" aria-hidden="true"><i class="mote" style="--x:62.3%;--y:22.8%;--s:2.8px;--d:21.7s;--dl:-2.8s;--tw:4.2s"></i><i class="mote" style="--x:43.5%;--y:42.8%;--s:2.5px;--d:19.2s;--dl:-12.0s;--tw:5.5s"></i><i class="mote" style="--x:2.2%;--y:67.0%;--s:2.6px;--d:21.6s;--dl:-12.2s;--tw:5.4s"></i><i class="mote" style="--x:14.3%;--y:22.5%;--s:2.3px;--d:21.1s;--dl:-12.8s;--tw:3.2s"></i><i class="mote" style="--x:15.0%;--y:5.7%;--s:2.7px;--d:18.3s;--dl:-10.5s;--tw:5.0s"></i><i class="mote" style="--x:6.0%;--y:58.8%;--s:5.4px;--d:20.6s;--dl:-17.8s;--tw:5.5s"></i><i class="mote" style="--x:7.4%;--y:32.3%;--s:2.3px;--d:21.2s;--dl:-12.9s;--tw:2.9s"></i><i class="mote" style="--x:34.7%;--y:54.4%;--s:3.9px;--d:12.6s;--dl:-22.5s;--tw:2.7s"></i><i class="mote" style="--x:65.8%;--y:68.2%;--s:4.6px;--d:23.3s;--dl:-12.7s;--tw:3.3s"></i><i class="mote" style="--x:36.8%;--y:51.7%;--s:4.7px;--d:16.0s;--dl:-22.7s;--tw:2.6s"></i><i class="mote" style="--x:38.7%;--y:2.8%;--s:3.3px;--d:23.9s;--dl:-2.8s;--tw:5.9s"></i><i class="mote" style="--x:70.6%;--y:48.2%;--s:2.2px;--d:17.1s;--dl:-16.6s;--tw:2.8s"></i><i class="mote" style="--x:23.3%;--y:6.4%;--s:5.0px;--d:22.9s;--dl:-22.2s;--tw:5.1s"></i><i class="mote" style="--x:44.9%;--y:4.4%;--s:3.7px;--d:20.9s;--dl:-18.1s;--tw:2.6s"></i><i class="mote" style="--x:0.6%;--y:6.2%;--s:5.2px;--d:12.5s;--dl:-9.4s;--tw:4.2s"></i><i class="mote" style="--x:68.9%;--y:9.5%;--s:2.9px;--d:21.0s;--dl:-2.1s;--tw:3.1s"></i><i class="mote" style="--x:2.0%;--y:67.1%;--s:2.8px;--d:17.5s;--dl:-9.1s;--tw:5.9s"></i><i class="mote" style="--x:55.5%;--y:42.1%;--s:3.7px;--d:14.5s;--dl:-20.1s;--tw:2.9s"></i><i class="mote" style="--x:48.5%;--y:20.7%;--s:3.0px;--d:16.9s;--dl:-4.5s;--tw:4.6s"></i><i class="mote" style="--x:5.5%;--y:1.3%;--s:2.5px;--d:12.2s;--dl:-21.1s;--tw:4.3s"></i><i class="mote" style="--x:52.9%;--y:54.5%;--s:2.6px;--d:23.4s;--dl:-9.2s;--tw:4.1s"></i><i class="mote" style="--x:38.1%;--y:48.7%;--s:4.7px;--d:13.5s;--dl:-19.9s;--tw:4.0s"></i><i class="mote" style="--x:19.6%;--y:60.5%;--s:5.1px;--d:22.2s;--dl:-7.8s;--tw:5.7s"></i><i class="mote" style="--x:60.5%;--y:67.9%;--s:4.6px;--d:24.0s;--dl:-11.5s;--tw:5.1s"></i><i class="mote" style="--x:60.9%;--y:36.7%;--s:3.8px;--d:16.2s;--dl:-20.8s;--tw:3.8s"></i><i class="mote" style="--x:58.2%;--y:39.3%;--s:4.5px;--d:15.0s;--dl:-1.9s;--tw:4.9s"></i><i class="mote" style="--x:11.3%;--y:25.2%;--s:4.7px;--d:11.6s;--dl:-21.9s;--tw:4.6s"></i><i class="mote" style="--x:43.8%;--y:47.4%;--s:2.2px;--d:11.3s;--dl:-17.3s;--tw:4.6s"></i><i class="mote" style="--x:49.9%;--y:57.6%;--s:2.9px;--d:13.1s;--dl:-23.3s;--tw:2.7s"></i><i class="mote" style="--x:40.2%;--y:43.7%;--s:5.3px;--d:12.1s;--dl:-16.9s;--tw:2.8s"></i><i class="mote" style="--x:35.4%;--y:43.4%;--s:5.0px;--d:11.6s;--dl:-18.0s;--tw:3.0s"></i><i class="mote" style="--x:31.6%;--y:68.7%;--s:5.0px;--d:12.0s;--dl:-0.1s;--tw:2.6s"></i><i class="mote" style="--x:60.9%;--y:2.7%;--s:4.7px;--d:21.5s;--dl:-19.6s;--tw:5.8s"></i><i class="mote" style="--x:49.4%;--y:57.7%;--s:3.9px;--d:19.7s;--dl:-1.7s;--tw:4.4s"></i><i class="mote" style="--x:77.2%;--y:27.2%;--s:4.5px;--d:13.3s;--dl:-11.6s;--tw:4.4s"></i><i class="mote" style="--x:60.0%;--y:22.6%;--s:3.6px;--d:13.5s;--dl:-13.9s;--tw:5.8s"></i><i class="mote" style="--x:30.2%;--y:46.2%;--s:3.9px;--d:13.5s;--dl:-16.7s;--tw:3.2s"></i><i class="mote" style="--x:47.9%;--y:69.6%;--s:3.1px;--d:19.7s;--dl:-8.1s;--tw:4.8s"></i><i class="mote" style="--x:14.9%;--y:35.0%;--s:4.7px;--d:13.8s;--dl:-8.5s;--tw:3.3s"></i><i class="mote" style="--x:12.3%;--y:46.9%;--s:4.9px;--d:17.8s;--dl:-10.7s;--tw:3.6s"></i><i class="mote" style="--x:18.7%;--y:66.0%;--s:3.7px;--d:19.9s;--dl:-6.7s;--tw:3.1s"></i><i class="mote" style="--x:0.7%;--y:20.7%;--s:3.5px;--d:17.8s;--dl:-14.8s;--tw:4.9s"></i><i class="mote" style="--x:68.4%;--y:56.1%;--s:4.4px;--d:21.5s;--dl:-13.0s;--tw:4.2s"></i><i class="mote" style="--x:71.4%;--y:62.6%;--s:3.4px;--d:22.3s;--dl:-10.3s;--tw:5.1s"></i></div>
 <div class="wrap">
   <h1>Seattle fences, built straight and left tidy.</h1>
   <p class="lede">A family-owned crew from Redmond and Woodinville. Wood, vinyl, chain link and metal fences and gates, installed and repaired, with the yard cleaned up before we go.</p>
   <div class="btns"><a class="btn" href="estimate/">Free estimate {ICON_ARROW}</a><a class="btn line" href="tel:{PHONE_TEL}">{ICON_PHONE} {PHONE}</a></div>
 </div>
 <div class="pk" aria-hidden="true"></div>
</section>
<section class="trust">
 <div class="wrap"><ul>
  <li><b>10-year warranty</b><span>On standard fences. Post-on-pipe gets 25 years.</span></li>
  <li><b>Free estimate</b><span>The site visit, consultation and estimate cost nothing.</span></li>
  <li><b>Registered contractor</b><span>Washington license {LICENSE}.</span></li>
  <li><b>Call any time</b><span>Calls are accepted 24/7 at <span class="nw" style="display:inline">{PHONE}</span>.</span></li>
 </ul></div>
</section>
{offer}
<section class="sec dark build">
 <div class="wrap">
  <h2>What we build</h2>
  <p class="intro">Pick a material, or tell us the problem and we will point you to the right fix.</p>
  <div class="tiles">{tiles}</div>
 </div>
</section>

<section class="sec cream">
 <div class="wrap split">
  <figure class="fam"><img src="assets/img/installer.webp" width="600" height="800" alt="A Tidy Beaver installer marking a measurement on a fence post" loading="lazy"><figcaption><img src="assets/img/mascot.webp" width="249" height="300" alt="" loading="lazy"><span>Family-owned<small>Redmond and Woodinville, Washington</small></span></figcaption></figure>
  <div>
   <h2>From first call to finished fence</h2>
   <p class="intro">You see the plan before we dig, and the yard looks tidy when we leave.</p>
   <ol class="steps">
    <li><b>Call or send a request</b><span>Tell us the address and what you want. It takes a few minutes.</span></li>
    <li><b>We visit your yard</b><span>We bring real material samples and walk the layout, gates included.</span></li>
    <li><b>You get a clear plan</b><span>A written estimate for the fence, gates and layout.</span></li>
    <li><b>We build and clean up</b><span>Our own crew does the work, and yard cleanup is included at no extra charge.</span></li>
   </ol>
  </div>
 </div>
</section>

<section class="sec dark">
 <div class="wrap split rev">
  <div class="frame" style="box-shadow:10px 10px 0 var(--ink)"><img src="assets/img/team.webp" width="1067" height="800" alt="The Tidy Beaver crew standing in front of their wrapped work van and car" loading="lazy"></div>
  <div>
   <h2>Family-owned, with two offices</h2>
   <p class="intro">You talk to the people who build your fence. Stop by or call, any day.</p>
   <div class="addr">
    <div><b>Redmond</b>{REDMOND[0]}<br>{REDMOND[1]}</div>
    <div><b>Woodinville</b>{WOODINVILLE[0]}<br>{WOODINVILLE[1]}</div>
   </div>
   <p style="margin-top:22px">We build across the Seattle area, including Seattle, Bellevue and Everett. Not sure we reach you? <a href="tel:{PHONE_TEL}">Call {PHONE}</a>.</p>
  </div>
 </div>
</section>

<section class="sec">
 <div class="wrap">
  <h2>What customers say</h2>
  <div class="quotes">
   <div class="q"><p>Exactly as promised.</p><cite>Diana, Google review</cite></div>
   <div class="q"><p>Finished the fence to perfection.</p><cite>Mario, Google review</cite></div>
   <div class="q"><p>We love our fence.</p><cite>Kasey, Google review</cite></div>
  </div>
  <div class="links"><a href="reviews/">About our reviews</a><a href="{GOOGLE}" rel="noopener" target="_blank">Read reviews on Google</a><a href="{YELP}" rel="noopener" target="_blank">Read reviews on Yelp</a></div>
 </div>
</section>

<section class="sec cream">
 <div class="wrap">
  <h2>Warranty and financing, in plain words</h2>
  <div class="two">
   <div><h3>Warranty</h3><p>Standard fences carry a 10-year warranty. Post-on-pipe carries 25 years, metal posts are covered for life, and metal, chain link and vinyl fences have a limited lifetime warranty.</p><a class="more" href="warranty/">See the warranty and how to make a claim</a></div>
   <div><h3>Financing</h3><p>Qualifying customers can finance through Wisetack at 0% APR for 12 months, subject to credit approval. Ask about it when you get your estimate.</p><a class="more" href="financing/">How financing works</a></div>
  </div>
 </div>
</section>
'''
    out += cta_block(d)
    out += footer(d)
    write('index.html', out)

def services_index():
    d = 1
    p = rel(d)
    tiles = ''
    for s in SERVICES:
        if s['img']:
            tiles += f'''<a class="tile" href="{s['slug']}/"><img class="p" src="{p}assets/img/{s['img']}" alt="{h(s['alt'])}" width="800" height="600" loading="lazy"><span class="t"><h3>{s['name']}</h3><p>{s['short']}</p></span></a>'''
        else:
            tiles += f'''<a class="tile red" href="{s['slug']}/"><img class="m" src="{p}assets/img/mascot.webp" width="249" height="300" alt="" loading="lazy"><span class="t"><h3>{s['name']}</h3><p>{s['short']}</p></span></a>'''
    out = head(f'Fence services | {NAME}', 'Wood, vinyl, chain link and metal fence installation, gates, repair, storm damage repair and staining in the Seattle area.', d)
    out += header(d, 'services/')
    out += page_head(d, 'Fence and gate services', 'Choose the work you need. Every job starts with a free site visit and estimate.', [('Services', 'services/')])
    out += f'<section class="sec"><div class="wrap"><div class="tiles" style="margin-top:0">{tiles}</div></div></section>'
    out += cta_block(d)
    out += footer(d)
    write('services/index.html', out)

def service_page(s):
    d = 2
    p = rel(d)
    pts = ''.join(f'<li>{x}</li>' for x in s['points'])
    body = ''.join(f'<p>{x}</p>' for x in s['body'])
    if s['img']:
        media = f'<div class="frame"><img src="{p}assets/img/{s["img"]}" width="800" height="600" alt="{h(s["alt"])}"></div>'
    else:
        media = f'<div class="frame" style="background:var(--red);box-shadow:10px 10px 0 var(--tan)"><img src="{p}assets/img/mascot.webp" width="249" height="300" alt="" style="height:300px;width:auto;margin:30px auto"></div>'
    out = head(f'{s["name"]} in Seattle | {NAME}', f'{s["lede"]} Free site visit and estimate from {NAME}.', d)
    out += header(d, 'services/')
    out += page_head(d, s['name'], s['lede'], [('Services', 'services/'), (s['name'], '')])
    out += f'''<section class="sec"><div class="wrap split">
 <div class="prose">{body}<h2>What you get</h2><ul>{pts}</ul>
  <table class="facts"><tr><th scope="row">Warranty</th><td>{s['warranty']}</td></tr><tr><th scope="row">Price</th><td>Quoted after a free site visit, so it fits your yard. <a href="{p}estimate/">Start your estimate</a>.</td></tr></table>
 </div>
 {media}
</div></section>'''
    out += cta_block(d)
    out += footer(d)
    write(f'services/{s["slug"]}/index.html', out)

def work():
    d = 1
    p = rel(d)
    def fig(f, w, hh, alt, cap):
        return f'<figure><img src="{p}assets/img/{f}" width="{w}" height="{hh}" alt="{h(alt)}" loading="lazy"><figcaption>{cap}</figcaption></figure>'
    L, P = (1144, 860), (644, 860)
    wood = [
        ('work-01.webp', L, 'Cedar privacy fence between black posts beside a yellow shrub', 'Cedar privacy fence with black posts'),
        ('work-02.webp', L, 'Cedar privacy fence and walk gate beside a small arbor and a dark house', 'Cedar fence and walk gate by an arbor'),
        ('work-03.webp', L, 'Cedar fence following a garden boundary beneath tall trees', 'Cedar fence along a wooded yard'),
        ('work-04.webp', L, 'Cedar privacy fence with stained posts along a side yard and gravel path', 'Stained posts along a side yard'),
        ('work-05.webp', L, 'Cedar privacy fence with capped posts beneath mature trees', 'Cedar fence under mature trees'),
        ('work-06.webp', P, 'Long cedar fence running along a roadside bank', 'A long cedar fence along a roadside bank'),
        ('hero.webp', (600, 800), 'Cedar privacy fence along a driveway', 'Cedar privacy fence along a driveway'),
        ('materials.webp', (600, 800), 'Cedar privacy fence with a metal-framed gate and a flower bed', 'Cedar fence with a metal-framed gate'),
        ('wood.webp', (800, 600), 'Cedar fence with capped posts beside a yard', 'Cedar fence with capped posts'),
    ]
    chain = [
        ('work-07.webp', L, 'Black chain link fence turning a corner beneath tall trees', 'Black chain link turning a corner'),
        ('work-08.webp', L, 'Black chain link fence and a walk gate beside a brick patio', 'Chain link and a walk gate by a patio'),
        ('work-09.webp', P, 'Black chain link fence along a long boundary across a dry lawn', 'Black chain link along a long boundary'),
        ('work-10.webp', L, 'Black chain link fence with gate openings across a lawn beside a house', 'Chain link with gates across a lawn'),
        ('work-11.webp', P, 'Black chain link fence following a long garden boundary beside grass', 'Chain link along a garden boundary'),
        ('work-12.webp', P, 'Black chain link fence beside a green yard and a narrow garden path', 'Chain link beside a green yard'),
        ('work-13.webp', P, 'Black chain link fence on uneven ground beside woodland undergrowth', 'Chain link across uneven ground'),
        ('work-14.webp', L, 'Black chain link fence above a stone wall beside steps toward the water', 'Chain link above a stone wall by the water'),
        ('work-15.webp', L, 'Black chain link fence with privacy slats beside a tree-lined side yard', 'Chain link with privacy slats'),
        ('chain.webp', (600, 800), 'Black chain link fence beside a gravel path', 'Black chain link beside a gravel path'),
    ]
    other = [
        ('vinyl.webp', (800, 600), 'Light gray vinyl privacy fence with a lattice top', 'Vinyl privacy fence with a lattice top (style example)'),
        ('metal.webp', (1024, 683), 'Black ornamental metal fence along a lawn', 'Ornamental metal fence (style example)'),
    ]
    crew = [
        ('team.webp', (1067, 800), 'The Tidy Beaver crew with their wrapped van and car', 'The crew and their wrapped vehicles'),
        ('installer.webp', (600, 800), 'Installer measuring a fence post', 'Measuring a post before we build'),
    ]
    def grp(id_, title, intro, items):
        figs = ''.join(fig(f, wh[0], wh[1], a, c) for f, wh, a, c in items)
        return f'<section class="sec{" cream" if id_ in ("chain","crew") else ""} work-grp" id="{id_}"><div class="wrap"><h2>{title}</h2><p class="intro">{intro}</p><div class="gal">{figs}</div></div></section>'
    out = head(f'Our work | {NAME}', 'Photos of wood, chain link, vinyl and metal fences built by Tidy Beaver Fencing in the Seattle area.', d)
    out += header(d, 'work/')
    out += page_head(d, 'Our work', 'Every fence photo in one place: cedar, chain link and more, plus the crew behind them.', [('Our work', 'work/')])
    out += '<nav class="jump" aria-label="Photo groups"><div class="wrap"><a href="#wood">Wood fences</a><a href="#chain">Chain link</a><a href="#styles">Vinyl and metal</a><a href="#crew">The crew</a></div></nav>'
    out += grp('wood', 'Wood fences', 'Cedar privacy fences, gates and capped posts.', wood)
    out += grp('chain', 'Chain link fences', 'Black chain link around yards, gardens and slopes.', chain)
    out += grp('styles', 'Vinyl and metal styles', 'Two more materials we install. These show the style, not a specific customer job.', other)
    out += grp('crew', 'The crew', 'The people who build your fence.', crew)
    out += cta_block(d, 'Want one like these?', 'Tell us about your yard. The site visit and estimate are free.')
    out += footer(d)
    write('work/index.html', out)

def reviews():
    d = 1
    out = head(f'Reviews | {NAME}', 'What Seattle-area homeowners say about Tidy Beaver Fencing, with links to read more on Google and Yelp.', d)
    out += header(d, 'reviews/')
    out += page_head(d, 'What customers say', 'Homeowners around Seattle leave reviews on Google and Yelp. Here is a taste.', [('Reviews', 'reviews/')])
    out += f'''<section class="sec"><div class="wrap">
 <div class="quotes">
  <div class="q"><p>Exactly as promised.</p><cite>Diana, Google review</cite></div>
  <div class="q"><p>Finished the fence to perfection.</p><cite>Mario, Google review</cite></div>
  <div class="q"><p>We love our fence.</p><cite>Kasey, Google review</cite></div>
 </div>
 <div class="note"><b>Read the full reviews.</b> We link to the places customers actually wrote them, so you can read every one in full.
  <div class="links"><a href="{GOOGLE}" rel="noopener" target="_blank">Reviews on Google</a><a href="{YELP}" rel="noopener" target="_blank">Reviews on Yelp</a></div></div>
</div></section>'''
    out += cta_block(d)
    out += footer(d)
    write('reviews/index.html', out)

def financing():
    d = 1
    out = head(f'Fence financing | {NAME}', 'Financing for qualifying customers through Wisetack: 0% APR for 12 months, subject to credit approval.', d)
    out += header(d, 'financing/')
    out += page_head(d, 'Financing', 'Spread the cost of your fence over 12 months at 0% APR, if you qualify.', [('Financing', 'financing/')])
    out += f'''<section class="sec"><div class="wrap"><div class="prose">
 <h2>How it works</h2>
 <ol class="steps">
  <li><b>Get your estimate</b><span>We visit, measure and give you a written plan and price.</span></li>
  <li><b>Ask about financing</b><span>Tell us you want to finance. We will walk you through the next step.</span></li>
  <li><b>Apply with Wisetack</b><span>Wisetack is our financing partner. They decide who qualifies.</span></li>
 </ol>
 <div class="note"><b>The fine print, in plain words.</b> 0% APR for 12 months is for qualifying customers and is subject to credit approval. Not everyone will qualify. If you do not, you can still hire us and pay another way.</div>
 <p>Questions? Call <a href="tel:{PHONE_TEL}"><b>{PHONE}</b></a>.</p>
</div></div></section>'''
    out += cta_block(d, 'Want to see your number?', 'Start with a free estimate, then ask about financing.')
    out += footer(d)
    write('financing/index.html', out)

def warranty():
    d = 1
    out = head(f'Warranty | {NAME}', 'Tidy Beaver warranty lengths by fence type and how to make a claim.', d)
    out += header(d, 'warranty/')
    out += page_head(d, 'Warranty', 'How long your fence is covered, and what to do if something goes wrong.', [('Warranty', 'warranty/')])
    out += f'''<section class="sec"><div class="wrap"><div class="prose">
 <h2>How long you are covered</h2>
 <table class="facts">
  <tr><th scope="row">Standard fence</th><td>10 years</td></tr>
  <tr><th scope="row">Post-on-pipe upgrade</th><td>25 years</td></tr>
  <tr><th scope="row">Metal posts</th><td>Lifetime</td></tr>
  <tr><th scope="row">Metal, chain link and vinyl fences</th><td>Limited lifetime</td></tr>
 </table>
 <h2>If something goes wrong</h2>
 <ol class="steps">
  <li><b>Find your estimate</b><span>Keep the original estimate. It shows what we built for you.</span></li>
  <li><b>Take photos</b><span>Photograph the problem so we can see it.</span></li>
  <li><b>Call us</b><span>Call <a href="tel:{PHONE_TEL}">{PHONE}</a> and tell us what you see.</span></li>
 </ol>
 <div class="note">Ask for the written warranty terms when you get your estimate, so you know exactly what is covered for your fence.</div>
</div></div></section>'''
    out += cta_block(d)
    out += footer(d)
    write('warranty/index.html', out)

FAQ = [
    ('Is the estimate really free?', 'Yes. The site visit, the consultation and the estimate are free.'),
    ('How do I get a price?', f'Send a request on the <a href="../estimate/">estimate page</a> or call <a href="tel:{PHONE_TEL}">{PHONE}</a>. We visit your yard, measure and give you a written plan with the price. Fences are priced for your yard, so we do not guess online.'),
    ('What fences do you build?', 'Wood, vinyl, chain link and metal fences, plus gates. We also repair fences, fix storm damage, and stain and restore wood fences.'),
    ('Do you clean up when you are done?', 'Yes. Yard cleanup is included at no extra charge.'),
    ('How long is the warranty?', 'Standard fences carry 10 years. Post-on-pipe carries 25 years, metal posts are covered for life, and metal, chain link and vinyl fences have a limited lifetime warranty. <a href="../warranty/">See the details</a>.'),
    ('Can I finance my fence?', 'Qualifying customers can finance through Wisetack at 0% APR for 12 months, subject to credit approval. <a href="../financing/">How financing works</a>.'),
    ('Can I see materials before I choose?', 'Yes. We bring real material samples to your home so you can compare them in your own yard.'),
    ('Are you licensed?', f'Yes. We are a Washington registered contractor, license {LICENSE}. You can <a href="{LNI}" rel="noopener" target="_blank">check it with the state</a>.'),
    ('Where do you work?', 'Across the Seattle area, from offices in Redmond and Woodinville, including Seattle, Bellevue and Everett. If you are not sure we reach you, give us a call.'),
    ('When can I call?', f'Any time. Calls are accepted 24/7 at <a href="tel:{PHONE_TEL}">{PHONE}</a>.'),
]

def faq():
    d = 1
    items = ''.join(f'<details><summary>{q}</summary><div><p>{a}</p></div></details>' for q, a in FAQ)
    ld = json.dumps({'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': [
        {'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': html.unescape(__import__('re').sub('<[^>]+>', '', a))}} for q, a in FAQ]})
    out = head(f'FAQ | {NAME}', 'Answers about estimates, materials, warranty, financing and service area from Tidy Beaver Fencing.', d, f'<script type="application/ld+json">{ld}</script>\n')
    out += header(d, 'faq/')
    out += page_head(d, 'Questions, answered', 'The things people ask us most.', [('FAQ', 'faq/')])
    out += f'<section class="sec"><div class="wrap"><div class="prose">{items}</div></div></section>'
    out += cta_block(d, 'Still have a question?', f'Call {PHONE} or send a request. We are happy to talk it through.')
    out += footer(d)
    write('faq/index.html', out)

def estimate():
    d = 1
    def opts(name, vals):
        return '<div class="opts">' + ''.join(f'<label class="opt"><input type="radio" name="{name}" value="{h(v)}"><span>{v}</span></label>' for v in vals) + '</div>'
    out = head(f'Free estimate | {NAME}', 'Tell us about your fence project in five quick steps. The site visit and estimate are free.', d)
    out += header(d, '')
    out += page_head(d, 'Free fence estimate', 'Five quick steps. We will follow up to set up your free site visit.', [('Free estimate', 'estimate/')])
    out += f'''<section class="sec"><div class="wrap"><div class="est">
 <noscript><div class="note"><b>This form needs JavaScript.</b> Please call <a href="tel:{PHONE_TEL}">{PHONE}</a> or email <a href="mailto:{EMAIL}">{EMAIL}</a>.</div></noscript>
 <div class="prog" aria-hidden="true"><i></i></div>
 <p class="stepn" id="stepn" aria-live="polite">Step 1 of 5</p>
 <form id="est" novalidate data-email="{EMAIL}" data-phone="{PHONE}">
  <fieldset data-step="need"><legend>What do you need?</legend>{opts('need', ['New fence', 'Replace an old fence', 'Repair a fence', 'A gate', 'Staining or restoration', 'Not sure yet'])}</fieldset>
  <fieldset data-step="material" hidden><legend>Which material?</legend>{opts('material', ['Wood', 'Vinyl', 'Chain link', 'Metal', 'Not sure yet'])}</fieldset>
  <fieldset data-step="length" hidden><legend>About how long?</legend>{opts('length', ['Under 50 feet', '50 to 100 feet', '100 to 200 feet', 'Over 200 feet', 'Not sure yet'])}</fieldset>
  <fieldset data-step="where" hidden><legend>Where is the project?</legend>
   <label class="fld"><b>City</b><input id="city" name="city" autocomplete="address-level2" placeholder="Redmond"></label>
   <label class="fld"><b>Anything else we should know? <small>(optional)</small></b><textarea id="notes" name="notes"></textarea></label>
  </fieldset>
  <fieldset data-step="contact" hidden><legend>How do we reach you?</legend>
   <label class="fld"><b>Name</b><input id="name" name="name" autocomplete="name"></label>
   <label class="fld"><b>Phone</b><input id="phone" name="phone" type="tel" autocomplete="tel" placeholder="425-555-0123"></label>
   <label class="fld"><b>Email <small>(phone or email is enough)</small></b><input id="email" name="email" type="email" autocomplete="email"></label>
   <p class="err" id="contact-err" role="alert" style="color:#9b1b12;font-weight:700"></p>
   <p style="font-size:16px">When you press send, your email app opens with your request filled in. Nothing is stored on this website.</p>
  </fieldset>
  <div class="nav-row">
   <button class="btn line" type="button" id="back" hidden>Back</button>
   <button class="btn" type="button" id="next" disabled>Next {ICON_ARROW}</button>
   <button class="btn" type="submit" id="send" hidden>Send my request</button>
  </div>
 </form>
 <div class="done" id="done" hidden>
  <h2>One more tap</h2>
  <p>Your email app should have opened with your request. Press send there and we will get back to you. If nothing opened, use one of these:</p>
  <div class="btns" style="margin-bottom:18px"><a class="btn" id="mail-link" href="mailto:{EMAIL}">Open my email app</a><a class="btn line" href="tel:{PHONE_TEL}">{ICON_PHONE} Call {PHONE}</a></div>
  <label class="fld"><b>Or copy this and email it to {EMAIL}</b><textarea id="copy-text" readonly></textarea></label>
  <button class="btn line" type="button" id="copy">Copy</button>
 </div>
</div></div></section>'''
    out += footer(d)
    write('estimate/index.html', out)

def privacy():
    d = 1
    out = head(f'Privacy | {NAME}', 'How this website handles your information.', d)
    out += header(d, '')
    out += page_head(d, 'Privacy', 'Short and plain.', [('Privacy', 'privacy/')])
    out += f'''<section class="sec"><div class="wrap"><div class="prose">
 <h2>What this website does with your information</h2>
 <p>This website does not use cookies, analytics or tracking tools. It does not store anything you type.</p>
 <p>The estimate form opens your own email app with your request filled in. Your request only reaches us when you press send in that email. We use what you send to answer your request and plan your estimate.</p>
 <p>Questions? Email <a href="mailto:{EMAIL}">{EMAIL}</a> or call <a href="tel:{PHONE_TEL}">{PHONE}</a>.</p>
</div></div></section>'''
    out += footer(d)
    write('privacy/index.html', out)

def main():
    # only remove what this script writes, so it is safe to point SITE at a repo root
    os.makedirs(SITE, exist_ok=True)
    for item in ('assets', 'services', 'work', 'reviews', 'financing', 'warranty', 'faq', 'estimate',
                 'privacy', 'index.html', 'robots.txt', '.nojekyll'):
        fp = os.path.join(SITE, item)
        if os.path.isdir(fp):
            shutil.rmtree(fp)
        elif os.path.exists(fp):
            os.remove(fp)
    shutil.copytree(os.path.join(SRC, 'img'), os.path.join(SITE, 'assets', 'img'),
                    ignore=shutil.ignore_patterns('*.png', 'matte*'))
    for n in ('favicon.png', 'apple-touch-icon.png'):
        shutil.copy(os.path.join(SRC, 'img', n), os.path.join(SITE, 'assets', 'img', n))
    shutil.copytree(os.path.join(SRC, 'fonts'), os.path.join(SITE, 'assets', 'fonts'))
    if os.path.isdir(os.path.join(SRC, 'video')):
        shutil.copytree(os.path.join(SRC, 'video'), os.path.join(SITE, 'assets', 'video'))
    os.makedirs(os.path.join(SITE, 'assets', 'css'))
    os.makedirs(os.path.join(SITE, 'assets', 'js'))
    shutil.copy(os.path.join(SRC, 'css', 'style.css'), os.path.join(SITE, 'assets', 'css', 'style.css'))
    shutil.copy(os.path.join(SRC, 'js', 'main.js'), os.path.join(SITE, 'assets', 'js', 'main.js'))
    home(); services_index()
    for s in SERVICES:
        service_page(s)
    work(); reviews(); financing(); warranty(); faq(); estimate(); privacy()
    write('.nojekyll', '')
    write('robots.txt', 'User-agent: *\nDisallow: /\n')
    print('built', sum(len(f) for _, _, f in os.walk(SITE)), 'files')

if __name__ == '__main__':
    main()
