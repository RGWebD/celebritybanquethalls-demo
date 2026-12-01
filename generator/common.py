import json
from html import escape as e
from pathlib import Path
from PIL import Image
from data import *
GEN=Path(__file__).parent
BASE='https://rgwebd.github.io/celebritybanquethalls-demo/'
REPO='/celebritybanquethalls-demo/'
DIM={}
def dims(n):
    if n not in DIM: DIM[n]=Image.open(GEN/'img'/f'{n}.webp').size
    return DIM[n]
def pic(n,alt,cls='',eager=False,attrs='',sizes='(max-width:700px) 100vw, 50vw'):
    w,h=dims(n); c=f' class="{cls}"' if cls else ''
    sw,sh=Image.open(GEN/'img'/f'{n}-sm.webp').size
    load='fetchpriority="high"' if eager else 'loading="lazy"'
    ss=f'srcset="assets/img/{n}-sm.webp {sw}w, assets/img/{n}.webp {w}w" sizes="{sizes}"' if w>sw else ''
    return f'<img src="assets/img/{n}.webp" {ss} width="{w}" height="{h}" alt="{e(alt)}"{c} {load} decoding="async" {attrs}>'
ALT={'blush-throne':'Blush and lavender throne backdrop with white florals and draped ceiling','ivory-throne':'Ivory throne with white roses, greenery and gold arches',
'ceremony-aisle':'White ceremony aisle lined with lavender florals and clear chairs','plum-table':'Plum linens, gold runners and tall white centerpieces set for dinner',
'plum-setting':'Plum napkins, gold-rim chargers and glassware on a round table','table-number':'Gold-framed table number and reserved card on a plum table',
'bar':'The bar with lit shelves and a mirror backsplash','emerald-hall':'Hall dressed in emerald light with ruffled chair covers and hanging greenery',
'pink-throne':'Pink tufted throne framed by roses, candles and gold accents','blue-arch':'Royal blue and silver throne under a lit crystal arch',
'guestbook':'Sequined guest-book table with crystal candle holders and a light-up reindeer','rose-hall':'Round tables with burgundy and blush rose centerpieces under white drapes',
'teddy-tables':'Tables with gold chargers and teddy-bear centerpieces','blush-long-table':'Long head table with blush florals beneath a draped ceiling',
'amber-hall':'Hall glowing in amber light with red centerpieces','amber-tables':'Amber-lit round tables and gold chargers under hanging florals',
'candles':'Pillar candles in glass cylinders on a sequin tablecloth','emerald-table':'Emerald and gold table with candles, a green rose and a framed table number',
'cards-table':'Crystal card box ringed with lavender and ivory flowers','violet-room':'Violet-lit room with royal blue chair sashes and floral centerpieces',
'red-table':'Red and gold banquet table with red chairs and rose walls','red-hall':'Red-and-white hall with a throne, rose wall and long head table',
'red-lounge':'Red-carpet lounge with a blush throne, gold shelving and red roses','blue-room':'Blue-lit room with white drapes and silver place settings',
'sequin-table':'Sequin table with gold chargers and stemware','gold-night':'Throne set in warm gold light with glowing floral moons','blue-white':'Blue-lit head table in a white, crystal-hung hall'}
def img(n,cls='',eager=False,sizes='(max-width:700px) 100vw, 50vw'): return pic(n,ALT[n],cls,eager,sizes=sizes)
P={'phone':'<path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1.9.4 1.8.7 2.7a2 2 0 0 1-.5 2.1L8 9.8a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.5c.9.3 1.8.6 2.7.7a2 2 0 0 1 1.7 2z"/>',
'chat':'<path d="M21 12a8 8 0 0 1-11.6 7.1L4 21l1.9-5.4A8 8 0 1 1 21 12z"/><path d="M8 11h.01M12 11h.01M16 11h.01"/>',
'pin':'<path d="M21 10c0 7-9 13-9 13S3 17 3 10a9 9 0 0 1 18 0z"/><circle cx="12" cy="10" r="3"/>','mail':'<rect x="2" y="4" width="20" height="16" rx="3"/><path d="m22 7-10 6L2 7"/>',
'arrow':'<path d="M5 12h14M13 5l7 7-7 7"/>','clock':'<circle cx="12" cy="12" r="10"/><path d="M12 6v6l4 2"/>','star':'<path d="m12 2 3.1 6.3 6.9 1-5 4.9 1.2 6.8L12 17.8 5.8 21l1.2-6.8-5-4.9 6.9-1z"/>',
'users':'<path d="M17 21v-2a4 4 0 0 0-4-4H5a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M23 21v-2a4 4 0 0 0-3-3.9M16 3.1a4 4 0 0 1 0 7.8"/>',
'car':'<path d="M5 17h14M3 13l2-6h14l2 6v5h-3v-2H6v2H3z"/><circle cx="7.5" cy="13.5" r="1"/><circle cx="16.5" cy="13.5" r="1"/>',
'ring':'<circle cx="12" cy="15" r="6"/><path d="m9 5 3-3 3 3-3 3z"/>','crown':'<path d="m2 18 2-11 5 5 3-7 3 7 5-5 2 11z"/><path d="M4 21h16"/>',
'door':'<path d="M4 21V4a1 1 0 0 1 1-1h11a1 1 0 0 1 1 1v17M2 21h20"/><circle cx="13.5" cy="12" r=".8"/>','glass':'<path d="M8 22h8M12 15v7M6 3h12l-1 7a5 5 0 0 1-10 0z"/>',
'chef':'<path d="M6 14a4 4 0 1 1 1.5-7.7A4.5 4.5 0 0 1 16.5 6.3 4 4 0 1 1 18 14v6H6z"/><path d="M6 17h12"/>','wifi':'<path d="M5 12.5a10 10 0 0 1 14 0M8.5 16a5 5 0 0 1 7 0M2 9a15 15 0 0 1 20 0"/><circle cx="12" cy="19.5" r=".8"/>',
'access':'<circle cx="12" cy="4" r="2"/><path d="M12 7v6h5l2 6M7 10.5A6 6 0 1 0 15 19"/>','road':'<path d="M4 21 8 3M20 21 16 3M12 4v3M12 11v3M12 18v3"/>',
'chand':'<path d="M12 2v5M5 10h14M7 10l-2 5M17 10l2 5M12 10v5M4 15h4M10 15h4M16 15h4M5 15v2M12 15v2M19 15v2"/>',
'g':'<path d="M21.8 12.2c0-.7-.1-1.4-.2-2H12v3.9h5.5a4.7 4.7 0 0 1-2 3.1v2.6h3.3c1.9-1.8 3-4.4 3-7.6z"/><path d="M12 22c2.7 0 5-.9 6.7-2.4l-3.3-2.6c-.9.6-2 1-3.4 1-2.6 0-4.8-1.8-5.6-4.1H3v2.6A10 10 0 0 0 12 22z"/><path d="M6.4 13.9a6 6 0 0 1 0-3.8V7.5H3a10 10 0 0 0 0 9z"/><path d="M12 6c1.5 0 2.8.5 3.8 1.5l2.9-2.9A10 10 0 0 0 3 7.5l3.4 2.6C7.2 7.8 9.4 6 12 6z"/>',
'fb':'<path d="M18 2h-3a5 5 0 0 0-5 5v3H7v4h3v8h4v-8h3l1-4h-4V7a1 1 0 0 1 1-1h3z"/>','x':'<path d="M18 6 6 18M6 6l12 12"/>','plus':'<path d="M12 5v14M5 12h14"/>',
'film':'<rect x="2" y="3" width="20" height="18" rx="2"/><path d="M7 3v18M17 3v18M2 8h5M2 13h5M2 18h5M17 8h5M17 13h5M17 18h5"/>'}
def ic(n,cls=''): return f'<svg class="ic {cls}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{P[n]}</svg>'
NAV=[('index.html','Home'),('venue.html','The Hall'),('events.html','Events'),('packages.html','Packages'),('gallery.html','Gallery'),('reviews.html','Reviews'),('contact.html','Contact')]
EVNAV=[('events.html','All events'),('weddings.html','Weddings'),('quinceaneras.html','Quinceañeras & Sweet 16s'),('events.html#celebrations','Birthdays & showers'),('events.html#corporate','Corporate events')]
def stars(v,cls=''): return f'<span class="stars {cls}" style="--v:{v}" role="img" aria-label="{v} out of 5 stars"><i></i></span>'
def gbp_link(txt='See us on Google',cls='gbp'): return f'<a class="{cls}" href="{GBP}" target="_blank" rel="noopener">{ic("g")}<span>{txt}</span></a>'
def rating_chip(cls=''): return f'<a class="rating {cls}" href="{GBP}" target="_blank" rel="noopener" aria-label="Rated {RATING} out of 5 from {NREV} Google reviews. Open our Google Business Profile">{stars(RATING)}<b>{RATING}</b><span>{NREV} Google reviews</span></a>'
def status(): return '<span class="status" data-status><span class="dot"></span><span class="txt">Office open daily</span></span>'
def call_btn(cls='',txt=None): return f'<a class="btn tk {cls}" href="{TEL}" data-mag>{ic("phone")}<span>{txt or "Call "+PHONE}</span></a>'
def text_btn(cls='ghost',txt='Text us'): return f'<a class="btn {cls}" href="{SMS}">{ic("chat")}<span>{txt}</span></a>'
def plan_btn(cls='ghost',txt='Plan your event',topic=None):
    q=f'?event={topic}' if topic else ''
    return f'<a class="btn {cls}" href="contact.html{q}#planner">{ic("film")}<span>{txt}</span></a>'
def sec_h(kicker,title,lead='',cls=''):
    l=f'<p class="lead">{lead}</p>' if lead else ''
    return f'<header class="sh {cls}"><p class="kick"><span class="bulbs" aria-hidden="true"></span>{kicker}</p><h2 data-split>{title}</h2>{l}</header>'
def bulbs_frame(): return '<span class="bframe" aria-hidden="true"></span>'
def review_card(r,short=False,cls=''):
    t=r.get('short') if short and r.get('short') else r['text']
    return f'''<figure class="clip {cls}"><div class="clip-top"><span class="press">{e(r.get('tag','Google review'))}</span>{stars(r['stars'])}</div><blockquote class="rq"><p>“{e(t)}”</p></blockquote><figcaption><b>{e(r['name'])}</b><span>Google review · {e(r['age'])}</span></figcaption></figure>'''
def cta_band(title,sub,img_n=None,word='PREMIERE'):
    bg=f'<div class="cta-bg">{img(img_n,sizes="100vw")}</div>' if img_n else '<div class="cta-bg graphic"></div>'
    return f'''<section class="cta-band" aria-labelledby="cta-h">{bg}<span class="spot s1" aria-hidden="true"></span><span class="spot s2" aria-hidden="true"></span><p class="giant" aria-hidden="true">{word}</p>
<div class="wrap cta-in"><p class="kick lt">Lights · Camera · Celebrate</p><h2 id="cta-h" data-split>{title}</h2><p class="lead">{sub}</p>
<div class="ctas">{call_btn('xl')}{text_btn('ghost lt xl','Text '+TEXT)}{plan_btn('ghost lt xl')}</div>{rating_chip('lt')}</div></section>'''
def phero(kicker,title,lead,photo,label,crumbs,extra=''):
    cr=' <span aria-hidden="true">/</span> '.join([f'<a href="index.html">Home</a>']+[f'<a href="{h}">{t}</a>' if h else f'<span aria-current="page">{t}</span>' for t,h in crumbs])
    return f'''<section class="phero"><div class="curtain l" aria-hidden="true"></div><div class="curtain r" aria-hidden="true"></div><canvas class="glitter" aria-hidden="true"></canvas>
<div class="wrap phero-in"><div class="phero-tx"><nav class="crumbs" aria-label="Breadcrumb">{cr}</nav><p class="kick lt"><span class="bulbs" aria-hidden="true"></span>{kicker}</p><h1 data-split>{title}</h1><p class="lead">{lead}</p><div class="ctas">{call_btn()}{text_btn('ghost lt')}</div>{extra}</div>
<figure class="mframe sm">{bulbs_frame()}<div class="mscreen">{img(photo,eager=True)}</div><figcaption class="lboard"><span>Now showing</span><b>{label}</b></figcaption></figure></div></section>'''
