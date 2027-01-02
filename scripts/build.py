#!/usr/bin/env python3
"""Generate crawlable multilingual HTML. Python 3 standard library only."""
import json
import xml.etree.ElementTree as ET
from datetime import date
from html import escape as esc
from pathlib import Path
from xml.sax.saxutils import escape as xml
from locales import translations
from markets import localize, store_nav
from listening import LABELS
from extras import EXTRAS
from taglines import IN_STEP, TAGLINES
from search_copy import ABOUT, SEARCH, EXTRA_FAQ
from positioning import FACTS
from legal_pages import render_legal
from strengths import apply as apply_strengths
from guides import PAIRS, home_guide_section, write_guides

ROOT = Path(__file__).resolve().parents[1]
CONFIG = json.loads((ROOT / 'config.json').read_text(encoding='utf-8'))
BASE = CONFIG['base_url'].rstrip('/')
STORE = CONFIG['app_store_url'].strip()
PLAY = CONFIG['play_store_url'].strip()
if not STORE.startswith('https://apps.apple.com/') or not PLAY.startswith('https://play.google.com/store/apps/details?id='):
    raise ValueError('Both store listings are required')
STORES = [STORE, PLAY]
# The App Store button carries a campaign tag, so App Store Connect (Acquisition > Campaigns)
# shows installs that came from this site. The Google Play address stays plain in the HTML,
# so that search engines see the listing's own address; assets/site.js adds the Play Console
# tags when a visitor taps the button. Schema and llms.txt keep the plain addresses.
APPLE_CAMPAIGN = 'pt=129487825&ct=dubsee.app'
STORE_BUTTON = f'{STORE}?{APPLE_CAMPAIGN}&mt=8'
PLAY_BUTTON = PLAY
STORE_BUTTONS = [STORE_BUTTON, PLAY_BUTTON]
LOCALES = translations()
assert set(LOCALES) == set(EXTRAS) == set(SEARCH) == set(ABOUT)
assert set(LOCALES) == set(json.loads((ROOT / "scripts/supported-languages.json").read_text(encoding='utf-8'))["languages"])

APP_LANGUAGES = list(LOCALES)
localize(LOCALES, EXTRAS, FACTS, SEARCH, ABOUT, EXTRA_FAQ)
apply_strengths(FACTS, SEARCH, ABOUT, EXTRA_FAQ)
HREFLANG = {c: ('pt-BR' if c=='pt-br' else c) for c in LOCALES}

PATHS = {
 'arrow': '<path d="m5 12 14 0m-5-5 5 5-5 5"/>',
 'left': '<path d="m14 6-6 6 6 6"/>',
 'right': '<path d="m10 6 6 6-6 6"/>',
 'globe': '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3a18 18 0 0 1 0 18 18 18 0 0 1 0-18Z"/>',
 'menu': '<path d="M5 8h14M5 16h14"/>',
 'link': '<path d="m10 14 4-4m-6 6-1 1a4 4 0 0 1-6-6l4-4a4 4 0 0 1 6 0m2 0 1-1a4 4 0 0 1 6 6l-4 4a4 4 0 0 1-6 0"/>',
 'play': '<path d="m9 5 10 7-10 7Z"/>',
 'check': '<path d="m5 12 4 4L19 6"/>',
 'wave': '<path d="M4 10v4m4-8v12m4-16v20m4-16v12m4-8v4"/>',
 'headphones': '<path d="M4 14v-3a8 8 0 0 1 16 0v3M4 12h3v8H4a2 2 0 0 1-2-2v-4a2 2 0 0 1 2-2Zm16 0h-3v8h3a2 2 0 0 0 2-2v-4a2 2 0 0 0-2-2Z"/>',
 'volume': '<path d="M11 4 5 9H2v6h3l6 5Zm4 4a6 6 0 0 1 0 8m3-11a10 10 0 0 1 0 14"/>',
 'book': '<path d="M4 4h6a2 2 0 0 1 2 2v15a3 3 0 0 0-3-2H3V4Zm16 0h-6a2 2 0 0 0-2 2v15a3 3 0 0 1 3-2h6V4Z"/>',
 'infinity': '<path d="M12 12C9 5 2 5 2 12s7 7 10 0 10-7 10 0-7 7-10 0Z"/>',
 'shield': '<path d="m12 3 8 3v6c0 5-8 9-8 9s-8-4-8-9V6Zm-4 9 3 3 5-6"/>',
 'google': '<path fill="#34a853" d="M3 2 13 12 17 8z"/><path fill="#4285f4" d="M3 2v20l10-10z"/><path fill="#fbbc04" d="m13 12 3.6-4 5.4 3q1.1 1 0 2l-5.4 3z"/><path fill="#ea4335" d="M3 22 13 12l4 4z"/>',
 'apple': '<path d="M16.4 1.3c.1 1.2-.4 2.4-1.1 3.3-.8.9-2 1.5-3.1 1.4-.2-1.2.4-2.4 1.1-3.2.8-.9 2-1.5 3.1-1.5ZM20.8 17c-.5 1.2-.8 1.7-1.5 2.8-1 1.4-2.3 3.1-3.9 3.1-1.4 0-1.8-.9-3.7-.9-1.9 0-2.3.9-3.8.9-1.5 0-2.7-1.5-3.7-3C1.4 15.7.4 10.5 2.2 7.7c1.2-2 3.2-3.1 5.1-3.1 1.6 0 2.6.9 3.9.9 1.2 0 2.1-.9 3.9-.9 1.5 0 3.2.8 4.4 2.2-3.9 2.2-3.3 7.9 1.3 10.2Z"/>'
}

def icon(name):
    return f'<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false">{PATHS[name]}</svg>'

def wave():
    heights = [8,16,23,12,27,34,21,12,29,19,9,25,33,17,24,13,28,17,10,22,14,7]
    return '<span class="wave" aria-hidden="true">'+''.join(f'<i style="--h:{h}px"></i>' for h in heights)+'</span>'

def url(code):
    return BASE + ('/' if code == 'en' else f'/{code}/')

def picture(prefix, name, alt, cls='', eager=False):
    widths = (800,1600) if name in ('study','craft') else ((640,1200) if name=='discover' else (600,1000))
    w,h = {'study':(800,343),'craft':(800,450),'discover':(640,427)}.get(name,(600,1301))
    loading = "eager" if eager else "lazy"
    priority = ' fetchpriority="high"' if eager else ""
    sizes = '(max-width:620px) 45vw, 300px' if eager else '(max-width:620px) 85vw, 550px'
    return f'<picture class="{cls}"><source type="image/webp" srcset="{prefix}assets/{name}-{widths[0]}.webp {widths[0]}w, {prefix}assets/{name}-{widths[1]}.webp {widths[1]}w" sizes="{sizes}"><img src="{prefix}assets/{name}-{widths[0]}.jpg" width="{w}" height="{h}" alt="{esc(alt)}" loading="{loading}"{priority} decoding="async"></picture>'

def store_links(compact=False):
    links = []
    for address, symbol, label, device in [(STORE_BUTTON, 'apple', 'App Store', 'iPhone'), (PLAY_BUTTON, 'google', 'Google Play', 'Android')]:
        content = '' if compact else f'<span>{label}<small>{device}</small></span>'
        cls = 'header-store' if compact else 'store-button'
        links.append(f'<a class="{cls}" href="{esc(address)}" rel="external" aria-label="{label} · DubSee · {device}" title="{label} · {device}">{icon(symbol)}{content}</a>')
    return f'<div class="{"store-shortcuts" if compact else "store-pair"}" dir="ltr">{"".join(links)}</div>'


def app_schema():
    return {
        '@type': 'SoftwareApplication', '@id': BASE+'/#app', 'name': 'DubSee', 'alternateName': 'DUBSEE',
        'applicationCategory': 'MultimediaApplication', 'operatingSystem': ['Android', 'iOS'],
        'isAccessibleForFree': True, 'inLanguage': APP_LANGUAGES, 'url': BASE+'/',
        'publisher': {'@id': BASE+'/#organization'}, 'image': BASE+'/assets/app-icon.png',
        'sameAs': STORES, 'downloadUrl': STORES, 'installUrl': STORES,
        'screenshot': [BASE+'/assets/android-en.jpg', BASE+'/assets/player-1000.webp'],
    }


def render(code):
    t = LOCALES[code] | EXTRAS[code] | FACTS[code]
    t['title'] = t['title'].rstrip('.。։')
    prefix = '' if code == 'en' else '../'
    def s(k): return esc(t[k])
    def brand(href="#main"): return f'<a class="brand" href="{href}" aria-label="DUBSEE"><img src="{prefix}assets/app-icon.png" width="37" height="37" alt=""><span class="brand-copy"><strong>DUBSEE</strong><small>{esc(TAGLINES[code])}</small></span></a>'
    alternates = '\n'.join(f'<link rel="alternate" hreflang="{HREFLANG[c]}" href="{url(c)}">' for c in LOCALES)
    def language_href(c):
        if c == "en" and not prefix:
            return "./"
        if c == "en":
            return ""
        return c + "/"
    def language_current(c):
        return ' aria-current="page"' if c == code else ""
    language_links = ''.join(f'<a class="language-option" data-code="{c}" lang="{c}" hreflang="{HREFLANG[c]}" href="{prefix}{language_href(c)}"{language_current(c)}>{esc(v["native"])}</a>' for c,v in LOCALES.items())
    search = SEARCH[code]
    about = ABOUT[code]
    title = search['title']
    summary = search['description']
    questions = [
        about, {'q':search['question'], 'a':search['answer']},
        {'q':t['compatible'], 'a':t['compatiblebody']}, {'q':t['free'], 'a':t['freebody']},
        *EXTRA_FAQ[code],
    ]
    schema = {
      '@context': 'https://schema.org', '@graph': [
        {'@type':'Organization','@id':BASE+'/#organization','name':'DUBSEE','alternateName':'DubSee','url':BASE+'/','logo':BASE+'/assets/app-icon.png','email':CONFIG['support_email'],'description':about['a']},
        {'@type':'WebSite','@id':'https://dubsee.app/#website','url':'https://dubsee.app/','name':'DUBSEE','alternateName':'DubSee','inLanguage':list(LOCALES),'publisher':{'@id':BASE+'/#organization'}},
        {'@type':'WebPage','@id':url(code)+'#webpage','url':url(code),'name':title,'description':summary,'inLanguage':HREFLANG[code],'isPartOf':{'@id':'https://dubsee.app/#website'},'about':{'@id':BASE+'/#app'},'mainEntity':{'@id':BASE+'/#app'}},
        {**app_schema(), 'mainEntityOfPage':{'@id':url(code)+'#webpage'}, 'description':about['a'],
         'featureList':[t['privacy_b'], t['sync_t'], IN_STEP[code], '31 '+t['languages'], t['unlimited'], t['backgroundbody'], t['boostbody'], t['librarybody']]},
        {'@type':'FAQPage','@id':url(code)+'#faq','inLanguage':HREFLANG[code],'mainEntity':[
            {'@type':'Question','name':item['q'],'acceptedAnswer':{'@type':'Answer','text':item['a']}} for item in questions
        ]}
      ]
    }
    steps = ''.join(f'<li><span class="step-icon">{icon(ic)}</span><span class="step-index">0{i}</span><h3>{s("step"+str(i))}</h3><p>{s("step"+str(i)+"body")}</p></li>' for i,ic in [(1,'link'),(2,'globe'),(3,'play')])
    def controls(target, count, label):
        dots = ''.join(f'<button type="button" class="carousel-dot" data-carousel-target="{target}" data-slide="{i}" aria-label="{esc(label)} {i+1} / {count}" aria-pressed="{str(i==0).lower()}"></button>' for i in range(count))
        return f'<div class="carousel-controls" data-controls="{target}"><button type="button" class="round-button" data-carousel-target="{target}" data-direction="-1" aria-label="{esc(label)} −1">{icon("left")}</button><div class="carousel-state"><div class="carousel-dots">{dots}</div><span class="carousel-count" data-carousel-count aria-live="polite">1 / {count}</span></div><button type="button" class="round-button" data-carousel-target="{target}" data-direction="1" aria-label="{esc(label)} +1">{icon("right")}</button></div>'
    gallery = ''.join(f'<figure>{picture(prefix,n,t[label])}<figcaption>{s(label)}</figcaption></figure>' for n,label in [('home','step3'),('open','step1'),('player','boost'),('languages','step2')])
    faq = ''.join(
        f'<details class="faq-item"{" open" if i == 0 else ""}><summary>{esc(item["q"])}</summary><p>{esc(item["a"])}</p></details>'
        for i, item in enumerate(questions)
    )
    android = 'android-tr' if code == 'tr' else 'android-en'
    example = {
        'tr': ('How does it work?', 'Nasıl çalışır?'),
        'en': ('¿Cómo funciona?', 'How does it work?'),
    }.get(code, ('How it works', t['how']))
    intro = search['answer'] if code in LABELS or code in ('en', 'tr') else about['a']
    guides_html = '' if code in LABELS else home_guide_section(code)
    compare_link = ''
    compare = next((p[code] for p in PAIRS if p.get('en', {}).get('slug') == 'compare' and code in p), None)
    if compare:
        compare_link = f'<p class="section-sub"><a class="text-link" href="{compare["slug"]}/">{esc(compare["teaser"])}{icon("arrow")}</a></p>'
    why_cards = ''.join(f'<article class="why-card">{icon(symbol)}<h3>{s(key + "_t")}</h3><p>{s(key + "_b")}</p></article>'
                        for key, symbol in [('privacy', 'shield'), ('sync', 'wave'), ('budget', 'check')])
    legal = ''.join(f'<a href="{file}.html">{s(k)} </a>' for k,file in [('privacy','privacy'),('terms','terms'),('support','support')])
    device_links = ""
    if code == "tr":
        device_links = '<p class="section-sub"><a class="text-link" href="android-youtube-video-cevirisi/">Android rehberi</a> · <a class="text-link" href="iphone-youtube-video-cevirisi/">iPhone rehberi</a></p>'
        legal += '<a rel="external" href="https://apps.apple.com/tr/app/id6814276744?l=tr">App Store Türkiye</a><a rel="external" href="https://play.google.com/store/apps/details?id=app.dublaj.mobile&amp;hl=tr">Google Play Türkçe</a>'
    legal += store_nav(code, STORE, PLAY)
    if code in LABELS:
        articles = [p[code] for p in PAIRS if code in p]
        device_links = ''.join(f'<p class="section-sub"><a class="text-link" href="{article["slug"]}/">{esc(article["h1"])}</a></p>' for article in articles)
    schema_json = json.dumps(schema,ensure_ascii=False).replace('<','\\u003c')
    og = f'<meta property="og:locale" content="{LABELS[code][5]}">' if code in LABELS else ''
    return f'''<!doctype html>
<html lang="{HREFLANG[code]}" dir="{'rtl' if code=='ar' else 'ltr'}">
<head>
<meta charset="utf-8"><meta name="apple-itunes-app" content="app-id=6814276744, affiliate-data={esc(APPLE_CAMPAIGN)}">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{esc(title)}</title><meta name="description" content="{esc(summary)}">
{('<meta name="google-site-verification" content="'+esc(CONFIG.get('google_site_verification',''),quote=True)+'">') if CONFIG.get('google_site_verification') else ''}
<meta name="theme-color" content="#ffffff"><meta name="robots" content="index,follow,max-image-preview:large">
<link rel="canonical" href="{url(code)}"><link rel="describedby" href="{BASE}/llms.txt" type="text/plain">
{alternates}<link rel="alternate" hreflang="x-default" href="{BASE}/">
<link rel="icon" href="{prefix}assets/app-icon.png" type="image/png"><link rel="apple-touch-icon" href="{prefix}assets/app-icon.png">
{og}<meta property="og:type" content="website"><meta property="og:site_name" content="DUBSEE"><meta property="og:title" content="{esc(title)}"><meta property="og:description" content="{esc(summary)}"><meta property="og:url" content="{url(code)}"><meta property="og:image" content="{BASE}/assets/og.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="800"><meta property="og:image:alt" content="{esc(summary)}">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{esc(title)}"><meta name="twitter:description" content="{esc(summary)}"><meta name="twitter:image" content="{BASE}/assets/og.jpg">
<link rel="stylesheet" href="{prefix}assets/site.css"><link rel="stylesheet" href="{prefix}assets/mobile-refinement.css"><script src="{prefix}assets/site.js" defer></script>
<script type="application/ld+json">{schema_json}</script>
</head>
<body>
<a class="skip" href="#main">{s('how')}</a>
<div class="header-shell"><header class="site-header wrap">{brand()}
<nav class="main-nav" id="main-nav" aria-label="DUBSEE"><a href="#how">{s('how')}</a><a href="#features">{s('features')}</a><a href="#faq">{s('faq')}</a></nav>
<div class="header-actions">{store_links(compact=True)}
<details class="language-picker"><summary aria-label="{s('languages')}">{icon('globe')}<span>{'BR' if code=='pt-br' else code.upper()}</span></summary><div class="language-panel"><input type="search" data-language-search placeholder="{s('languages')}" aria-label="{s('languages')}" autocomplete="off"><nav class="language-list" aria-label="{s('languages')}">{language_links}</nav></div></details>
<details class="mobile-menu"><summary aria-label="{s('how')} / {s('features')}">{icon('menu')}</summary><nav aria-label="DUBSEE"><a href="#how">{s('how')}</a><a href="#features">{s('features')}</a><a href="#faq">{s('faq')}</a><a href="privacy.html">{s('privacy')}</a><a href="terms.html">{s('terms')}</a><a href="support.html">{s('support')}</a></nav></details></div></header></div>
<main id="main">
<section class="hero"><div class="wrap">
<div class="hero-main"><div class="hero-copy">
<div class="hero-kicker">{icon('wave')}<span>Android &amp; iPhone</span></div>
<h1>{s('title')} <span>{s('accent')}</span></h1>
<p class="hero-lead">{s('lead')}</p>
<div class="cta-row">{store_links()}</div>
<a class="text-link see-how" href="#how">{s('how')}{icon('arrow')}</a></div>
<div class="device-pair">
<div class="device ios">{picture(prefix,'home',t['hero_alt'],eager=True)}</div>
<div class="device android"><img src="{prefix}assets/{android}.jpg" alt="DubSee · Android · {s('boost')}" width="1440" height="2560" decoding="async"></div>
<div class="spoken-example" aria-hidden="true"><span class="sound-symbol">{icon("wave")}</span><div><small dir="ltr">{esc(example[0])}</small><strong>{esc(example[1])}</strong></div>{wave()}</div>
</div></div>
<div class="metrics"><div class="metric"><strong>31</strong><span>{s('languages')}</span></div><div class="metric"><strong>10</strong><span>{s('voices')} · Pro</span></div><div class="metric">{icon('wave')}<span>{esc(IN_STEP[code])}</span></div></div></div></section>
<section class="section listen wrap" id="listen" lang="{code}"><h2 class="section-heading">{esc(search['heading'])}</h2><p class="section-sub" id="what">{esc(intro)}</p>{device_links}</section>
<section class="section why wrap" id="why"><h2 class="section-heading">{s('why')}</h2><div class="why-grid">{why_cards}</div>{compare_link}</section>
<section class="section wrap" id="how"><div class="how-heading"><div><p class="eyebrow">DUBSEE / 01</p><h2 class="section-heading">{s('how')}</h2></div><span class="brand-stamp"><img src="{prefix}assets/app-icon.png" alt="" width="32" height="32"></span></div><ol class="steps">{steps}</ol></section>
<section class="section life"><div class="wrap"><div class="life-heading"><div><p class="eyebrow">DUBSEE / 02</p><h2 class="section-heading">{s('life')}</h2></div></div><div class="stories" id="story-track" data-carousel tabindex="0" role="region" aria-label="{s('life')}"><article class="story study">{picture(prefix,'study',t['studybody'])}<div class="story-copy"><p class="eyebrow">01 / {s('study')}</p><h3>{s('study')}</h3><p>{s('studybody')}</p></div></article><article class="story craft">{picture(prefix,'craft',t['craftbody'])}<div class="story-copy"><p class="eyebrow">02 / {s('craft')}</p><h3>{s('craft')}</h3><p>{s('craftbody')}</p></div></article></div>{controls("story-track",2,t["life"])}</div></section>
<section class="section features wrap" id="features"><p class="eyebrow">DUBSEE / 03</p><h2 class="section-heading">{s('features')}<span class="blue">.</span></h2><div class="feature-tags"><span>{icon('wave')}{s('unlimited')}</span><span>{icon('shield')}{s('adfree')}</span><span>{icon('globe')}31 {s('languages')}</span><span>{icon('headphones')}Android &amp; iPhone</span></div><div class="feature-grid" id="feature-track" data-carousel tabindex="0" role="region" aria-label="{s('features')}"><article class="feature-card blue-card">{icon('headphones')}<h3>{s('background')}</h3><p>{s('backgroundbody')}</p><div class="mini-player" aria-hidden="true"><img src="{prefix}assets/app-icon.png" alt="" width="35" height="35">{wave()}{icon('play')}</div></article><article class="feature-card">{icon('volume')}<h3>{s('boost')}</h3><p>{s('boostbody')}</p><div class="boost-ui" aria-hidden="true"><div class="boost-label">{icon('volume')}<span>{icon("wave")}</span></div><div class="slider-art"></div></div></article><article class="feature-card">{icon('book')}<h3>{s('library')}</h3><p>{s('librarybody')}</p><div class="library-art" aria-hidden="true"><span>{icon('play')}</span><span>{icon('book')}</span><span>{icon('link')}</span></div></article></div>{controls("feature-track",3,t["features"])}<p class="feature-note">{s('budget_b')}</p></section>
<section class="gallery-section wrap" aria-labelledby="gallery-heading"><div class="gallery-head"><div><p class="eyebrow">DUBSEE / 04</p><h2 class="section-heading" id="gallery-heading">{s('gallery')}</h2></div><div class="gallery-controls"><button class="round-button" type="button" data-gallery-shift="-1" aria-label="{s('gallery')} −1">{icon('left')}</button><button class="round-button" type="button" data-gallery-shift="1" aria-label="{s('gallery')} +1">{icon('right')}</button></div></div><div class="gallery-track" tabindex="0" role="region" aria-label="{s('gallery')}">{gallery}</div></section>
{guides_html}
<section class="section faq-section" id="faq"><div class="wrap faq-layout"><div class="faq-intro"><p class="eyebrow">DUBSEE / 05</p><h2 class="section-heading">{s('faq')}<span class="blue">.</span></h2><a class="text-link" href="mailto:{esc(CONFIG['support_email'])}">{s('support')}{icon('arrow')}</a></div><div class="faq-list">{faq}</div></div></section>
<section class="closing wrap" id="download"><img src="{prefix}assets/app-icon.png" alt="DUBSEE" width="63" height="63"><h2 class="section-heading">{s('finish')}</h2>{store_links()}</section>
</main>
<footer class="site-footer"><div class="wrap"><div class="footer-top">{brand("https://dubsee.app/")}<nav class="footer-links" aria-label="{s('support')}">{legal}</nav></div><div class="footer-bottom"><p>{s('disclaimer')}</p><span class="copyright">© {date.today().year} DUBSEE</span></div></div></footer>

</body></html>'''

def build():
    previous_pages = {path.relative_to(ROOT).as_posix(): path.read_text(encoding='utf-8') for path in ROOT.rglob('*.html')}
    previous_dates = {}
    if (ROOT / 'sitemap.xml').exists():
        for entry in ET.parse(ROOT / 'sitemap.xml').getroot():
            location = entry.find('{*}loc')
            modified = entry.find('{*}lastmod')
            if location is not None and modified is not None:
                previous_dates[location.text] = modified.text
    for code in LOCALES:
        dest = ROOT if code == 'en' else ROOT/code
        dest.mkdir(exist_ok=True)
        page = render(code)
        (dest/'index.html').write_text(page,encoding='utf-8')
        for name in ['privacy','terms','support']:
            (dest/(name+'.html')).write_text(render_legal(ROOT,name,code,page,LOCALES,BASE),encoding='utf-8')
    icons = {'stores': store_links(), 'shortcuts': store_links(True), 'globe': icon('globe'), 'menu': icon('menu')}
    guide_pairs = write_guides(ROOT, LOCALES, BASE, app_schema(), CONFIG['support_email'], icons, date.today().year)
    # Hreflang stays in each page's <head>. The XML sitemap is loc plus lastmod.
    # sitemap.txt is the same list as plain text, which Google reads without an XML parser.
    updated = date.today().isoformat()
    locs = [url(code) for code in LOCALES]
    for code in ['en', 'tr']:
        for name in ['privacy', 'terms', 'support']:
            locs.append(url(code) + name + '.html')
    locs.append(BASE + '/delete-account.html')
    for group in guide_pairs:
        locs.extend(group.values())
    def url_block(loc):
        relative = loc.removeprefix(BASE + '/')
        filename = relative + 'index.html' if not relative or relative.endswith('/') else relative
        unchanged = previous_pages.get(filename) == (ROOT / filename).read_text(encoding='utf-8')
        modified = previous_dates.get(loc, updated) if unchanged else updated
        return (
            '  <url>\n'
            f'    <loc>{xml(loc)}</loc>\n'
            f'    <lastmod>{modified}</lastmod>\n'
            '  </url>'
        )
    sitemap = (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + '\n'.join(url_block(loc) for loc in locs) + '\n</urlset>\n'
    )
    (ROOT/'sitemap.xml').write_bytes(sitemap.encode('utf-8'))
    # Minimal URL-only sitemap for an independent Search Console fetch.
    minimal_sitemap = (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + ''.join(f'  <url><loc>{xml(loc)}</loc></url>\n' for loc in locs)
        + '</urlset>\n'
    )
    (ROOT/'sitemap-pages.xml').write_bytes(minimal_sitemap.encode('utf-8'))
    # Older submissions still use these URLs. Keep them in sync with the main sitemap.
    compatibility = minimal_sitemap.replace('<urlset ', '<urlset xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance" ')
    (ROOT/'sitemap-generated.xml').write_bytes(compatibility.encode('utf-8'))
    (ROOT/'sitemap-index.xml').write_text(
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<sitemapindex xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        f'  <sitemap><loc>{xml(BASE)}/sitemap.xml</loc></sitemap>\n'
        '</sitemapindex>\n', encoding='utf-8', newline='\n'
    )
    (ROOT/'sitemap.txt').write_bytes(('\n'.join(locs) + '\n').encode('utf-8'))
    (ROOT/'robots.txt').write_text(
        'User-agent: OAI-SearchBot\nAllow: /\n\n'
        'User-agent: GPTBot\nAllow: /\n\n'
        'User-agent: Googlebot\nAllow: /\n\n'
        'User-agent: Bingbot\nAllow: /\n\n'
        'User-agent: *\nAllow: /\n\n'
        f'Sitemap: {BASE}/sitemap.xml\n',
        encoding='utf-8', newline='\n'
    )
    (ROOT/'llms.txt').write_text(llms_text(), encoding='utf-8')
    print(f'Built {len(LOCALES)} languages, {sum(map(len,guide_pairs))} guide pages, sitemap.xml, sitemap.txt, robots.txt and llms.txt.')

def llms_text():
    pages = '\n'.join(f'- [{LOCALES[code]["native"]}]({url(code)}): {SEARCH[code]["heading"]}' for code in LOCALES)
    facts = '\n\n'.join(f'### {LOCALES[code]["native"]}\n\n{ABOUT[code]["q"]}\n\n{ABOUT[code]["a"]}' for code in LOCALES)
    guides = '\n'.join(f'- [{entry[code]["h1"]}]({url(code)}{entry[code]["slug"]}/)'
                       for entry in PAIRS for code in entry)
    answers = '\n\n'.join(f'### {item["q"]}\n\n{item["a"]}' for item in EXTRA_FAQ['en'])
    return f'''# DUBSEE

> {ABOUT['en']['a']}

- [Google Play for Android]({PLAY})
- [App Store for iPhone]({STORE})
- [Official website]({BASE}/)
- [Support]({BASE}/support.html) · {CONFIG['support_email']}

{FACTS['en']['compatiblebody']}

{FACTS['en']['budget_t']}. {FACTS['en']['budget_b']}

{LOCALES['en']['disclaimer']}

## Playback and devices

{answers}

## Language pages

{pages}

## Guides

{guides}

## What DUBSEE is, in each language

{facts}
'''

if __name__ == '__main__':
    build()
