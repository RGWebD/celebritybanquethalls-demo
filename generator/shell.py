from common import *
DAYS=['Monday','Tuesday','Wednesday','Thursday','Friday','Saturday','Sunday']
def org_ld():
    return {"@type":["EventVenue","LocalBusiness"],"@id":BASE+"#venue","name":NAME,"alternateName":["Celebrity Events Banquet Hall","Celebrity Events & Banquet Halls"],
     "description":"Wedding and event banquet hall in Jacksonville, Florida for up to 200 guests: weddings, quinceañeras, Sweet 16s, birthdays, baby showers and corporate events, with custom decor and a full event crew in every package.",
     "url":BASE,"image":[BASE+"assets/og-image.jpg",BASE+"assets/img/blush-throne.webp",BASE+"assets/img/ceremony-aisle.webp"],"logo":BASE+"assets/icon-512.png",
     "telephone":"+1-904-304-5554","email":EMAIL,"priceRange":"$$",
     "address":{"@type":"PostalAddress","streetAddress":STREET,"addressLocality":CITY,"addressRegion":REGION,"postalCode":ZIP,"addressCountry":"US"},
     "geo":{"@type":"GeoCoordinates","latitude":LAT,"longitude":LNG},"hasMap":GBP,"maximumAttendeeCapacity":CAPACITY,
     "openingHoursSpecification":[{"@type":"OpeningHoursSpecification","dayOfWeek":DAYS[:5]+["Sunday"],"opens":"09:00","closes":"17:00"},{"@type":"OpeningHoursSpecification","dayOfWeek":"Saturday","opens":"10:00","closes":"17:00"}],
     "sameAs":[GBP,FB],
     "amenityFeature":[{"@type":"LocationFeatureSpecification","name":n,"value":True} for n in ["Ceremony room","Bridal room","Equipped catering room","Bar","Free on-site parking (100+ spaces)","Wheelchair-accessible entrance","Wheelchair-accessible parking lot","Wheelchair-accessible restroom","Wi-Fi","Outside catering allowed"]],
     "aggregateRating":{"@type":"AggregateRating","ratingValue":RATING,"reviewCount":NREV,"bestRating":5},
     "review":[{"@type":"Review","author":{"@type":"Person","name":r['name']},"reviewRating":{"@type":"Rating","ratingValue":r['stars'],"bestRating":5},"reviewBody":r['text'],"publisher":{"@type":"Organization","name":"Google"}} for r in REVIEWS]}
def crumbs_ld(items):
    return {"@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":i+1,"name":n,"item":BASE+u} for i,(n,u) in enumerate([('Home','')]+items)]}
def nav_html(cur):
    li=[]
    for h,t in NAV:
        a=' aria-current="page"' if h==cur or (h=='events.html' and cur in('weddings.html','quinceaneras.html')) else ''
        if h=='events.html':
            sub=''.join(f'<a href="{u}">{n}</a>' for u,n in EVNAV)
            li.append(f'<li class="dd"><a href="{h}"{a}>{t}</a><button class="dd-btn" type="button" aria-expanded="false" aria-label="Events menu">{"▾"}</button><div class="dd-panel">{sub}</div></li>')
        else: li.append(f'<li><a href="{h}"{a}>{t}</a></li>')
    return ''.join(li)
def mnav_html(cur):
    out=[]
    for h,t in NAV:
        a=' aria-current="page"' if h==cur else ''
        out.append(f'<a href="{h}"{a}>{t}</a>')
        if h=='events.html': out.append('<div class="msub">'+''.join(f'<a href="{u}">{n}</a>' for u,n in EVNAV[1:])+'</div>')
    return ''.join(out)
def page(path,title,desc,body,ld=None,crumbs=None,home=False,og=None):
    url=BASE+('' if path=='index.html' else path)
    graph=[org_ld()] if home or path=='contact.html' else [{"@type":["EventVenue","LocalBusiness"],"@id":BASE+"#venue","name":NAME,"url":BASE,"telephone":"+1-904-304-5554","address":{"@type":"PostalAddress","streetAddress":STREET,"addressLocality":CITY,"addressRegion":REGION,"postalCode":ZIP,"addressCountry":"US"},"sameAs":[GBP,FB],"hasMap":GBP}]
    graph.append({"@type":"WebPage","@id":url+"#page","url":url,"name":title,"description":desc,"isPartOf":{"@type":"WebSite","name":NAME,"url":BASE},"about":{"@id":BASE+"#venue"}})
    if crumbs: graph.append(crumbs_ld(crumbs))
    if ld: graph+=ld
    ldj=json.dumps({"@context":"https://schema.org","@graph":graph},ensure_ascii=False).replace('</','<\\/')
    intro='''<div class="boot" hidden aria-hidden="true"><div class="boot-curtain l"></div><div class="boot-curtain r"></div><div class="boot-sign"><span class="bframe"></span><p class="boot-pre">Now showing</p><p class="boot-word">CELEBRITY</p><p class="boot-sub">Events &amp; Banquet Hall</p></div><button class="boot-skip" type="button">Skip intro</button></div>''' if home else ''
    ogi=BASE+'assets/og-image.jpg'
    return f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)}</title><meta name="description" content="{e(desc)}"><meta name="robots" content="noindex, nofollow"><link rel="canonical" href="{url}">
<meta property="og:type" content="website"><meta property="og:site_name" content="{e(NAME)}"><meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}"><meta property="og:url" content="{url}"><meta property="og:image" content="{ogi}"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{e(title)}"><meta name="twitter:description" content="{e(desc)}"><meta name="twitter:image" content="{ogi}">
<meta name="theme-color" content="#160b1f"><link rel="icon" href="favicon.ico" sizes="any"><link rel="icon" type="image/png" href="assets/fav-32.png"><link rel="apple-touch-icon" href="apple-touch-icon.png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Limelight&family=Playfair+Display:ital,wght@0,600;0,800;0,900;1,600;1,800&family=Jost:wght@400;500;600&family=Pinyon+Script&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/styles.css"><script type="application/ld+json">{ldj}</script></head>
<body class="{'home' if home else 'inner'}"><a class="skip" href="#main">Skip to content</a>{intro}
<div class="meter" aria-hidden="true"><i></i></div>
<header class="nav"><div class="wrap nav-in"><a class="brand" href="index.html" aria-label="{e(NAME)} home"><img src="assets/logo-gold-sm.png" width="66" height="70" alt=""><span class="bt"><b>Celebrity Events</b><small>&amp; Banquet Hall</small></span></a>
<nav aria-label="Main"><ul class="links">{nav_html(path)}</ul></nav>
<div class="nav-cta"><a class="btn sm ghost lt" href="{SMS}">{ic("chat")}<span>Text</span></a><a class="btn tk sm" href="{TEL}">{ic("phone")}<span>{PHONE}</span></a></div>
<button class="burger" type="button" aria-expanded="false" aria-controls="mnav" aria-label="Open menu"><span></span><span></span><span></span></button></div>
<div id="mnav" class="mnav"><nav aria-label="Mobile">{mnav_html(path)}</nav><div class="ctas">{call_btn()}{text_btn('ghost lt','Text '+TEXT)}</div></div></header>
<main id="main">{body}</main>
<footer class="foot"><div class="foot-lights" aria-hidden="true"></div><div class="wrap foot-in">
<div class="fcol fl1"><a href="index.html" class="fbrand"><img src="assets/logo-gold-sm.png" width="120" height="127" alt="{e(NAME)} logo" loading="lazy"></a><p>Wedding &amp; event banquet hall in Jacksonville, Florida. Up to 200 guests, custom decor and a full crew with every package.</p>{rating_chip('lt')}</div>
<div class="fcol"><h2 class="fh">Visit</h2><p><a href="{DIRS}" target="_blank" rel="noopener">{STREET}<br>{CITY}, {REGION} {ZIP}</a></p><p><a href="{TEL}">Call {PHONE}</a><br><a href="{SMS}">Text {TEXT}</a><br><a href="mailto:{EMAIL}">{EMAIL}</a></p>
<p class="gb">{gbp_link('Our Google Business Profile','gbp lt')}</p><p class="gb"><a class="gbp lt" href="{FB}" target="_blank" rel="noopener">{ic("fb")}<span>Facebook</span></a></p></div>
<div class="fcol"><h2 class="fh">Office hours</h2><ul class="fhours">{''.join(f'<li><span>{d}</span><span>{h}</span></li>' for d,h in HOURS_TXT)}</ul>{status()}</div>
<div class="fcol"><h2 class="fh">Explore</h2><ul class="flinks">{''.join(f'<li><a href="{h}">{t}</a></li>' for h,t in [('index.html','Home'),('venue.html','The Hall'),('events.html','Events'),('weddings.html','Weddings'),('quinceaneras.html','Quinceañeras & Sweet 16s'),('packages.html','Packages'),('gallery.html','Gallery'),('reviews.html','Reviews'),('faq.html','FAQ'),('contact.html','Contact')])}</ul></div></div>
<div class="wrap foot-base"><p>© {NAME} · {ADDR}</p><p class="egg">Psst — type <kbd>action</kbd> anywhere.</p></div></footer>
<div class="mbar"><a href="{TEL}">{ic("phone")}<span>Call</span></a><a href="{SMS}">{ic("chat")}<span>Text</span></a><a href="contact.html#planner">{ic("film")}<span>Plan</span></a></div>
<aside class="demo" aria-label="Design preview notice"><a href="https://github.com/RGWebD" target="_blank" rel="noopener">Design preview by RGWebD</a><button type="button" aria-label="Hide preview notice">×</button></aside>
<script src="assets/script.js" defer></script></body></html>'''
