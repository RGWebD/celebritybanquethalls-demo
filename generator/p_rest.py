from shell import *
def gphero(kicker,title,lead,crumbs,word='CELEBRITY'):
    cr=' <span aria-hidden="true">/</span> '.join([f'<a href="index.html">Home</a>']+[f'<a href="{h}">{t}</a>' if h else f'<span aria-current="page">{t}</span>' for t,h in crumbs])
    return f'''<section class="phero gp"><div class="curtain l" aria-hidden="true"></div><div class="curtain r" aria-hidden="true"></div><canvas class="glitter" aria-hidden="true"></canvas><div class="repeat" aria-hidden="true">{''.join('<span><img src="assets/logo-gold-sm.png" alt="" width="40" height="42"><b>Celebrity Events</b></span>' for _ in range(24))}</div>
<div class="wrap phero-in one"><div class="phero-tx"><nav class="crumbs" aria-label="Breadcrumb">{cr}</nav><p class="kick lt"><span class="bulbs" aria-hidden="true"></span>{kicker}</p><h1 data-split>{title}</h1><p class="lead">{lead}</p><div class="ctas">{call_btn()}{text_btn('ghost lt')}</div></div></div></section>'''
FIC={'Main banquet hall':'users','Ceremony room':'ring','Bridal room':'crown','Grand foyer':'chand','Equipped catering room':'chef','Bar':'glass','Parking':'car','Accessible':'access','Wi-Fi':'wifi','Easy to reach':'road'}
def features(items=FEATURES):
    return '<ul class="feats">'+''.join(f'<li data-r><span class="f-ic">{ic(FIC[t])}</span><h3>{t}</h3><p>{d}</p></li>' for t,d in items)+'</ul>'
def process():
    return '<ol class="takes">'+''.join(f'<li class="take" style="--i:{i}"><div class="clapper" aria-hidden="true"><span class="clap-top"></span><span class="clap-body"><b>{k}</b><i>Scene {i+1:02d}</i></span></div><h3>{t}</h3><p>{d}</p></li>' for i,(k,t,d) in enumerate(PROCESS))+'</ol>'
def faq_list(items):
    return '<div class="faqs">'+''.join(f'<details class="fq"><summary><span>{q}</span><i aria-hidden="true"></i></summary><p>{a}</p></details>' for q,a in items)+'</div>'
def faq_ld(items): return {"@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in items]}
def svc_ld(name,desc,path): return {"@type":"Service","name":name,"description":desc,"serviceType":name,"url":BASE+path,"provider":{"@id":BASE+"#venue"},"areaServed":{"@type":"City","name":"Jacksonville, FL"}}
def gallery_strip(names):
    return '<div class="strip">'+''.join(f'<figure class="polaroid" style="--r:{[-2.5,1.8,-1.2,2.4,-1.8][i%5]}deg" data-r><button type="button" class="lbx" data-full="assets/img/{n}.webp" aria-label="View larger: {e(ALT[n])}">{img(n,sizes="(max-width:700px) 80vw, 25vw")}</button></figure>' for i,n in enumerate(names))+'</div>'
def lightbox(): return '<div class="tlb" hidden role="dialog" aria-modal="true" aria-label="Photo viewer"><button class="tlb-x" type="button" aria-label="Close">×</button><button class="tlb-p" type="button" aria-label="Previous photo">‹</button><img alt=""><button class="tlb-n" type="button" aria-label="Next photo">›</button><p class="tlb-c" aria-live="polite"></p></div>'
def credits_block():
    return '<div class="credits big" data-credits><p class="cr-title">Every package · starring</p><p class="cr-star">You <span>&amp;</span> your guests</p><p class="cr-with">with</p><ol class="cr-list">'+''.join(f'<li style="--i:{i}"><span class="cr-role">{r}</span><span class="cr-dots" aria-hidden="true"></span><span class="cr-name">{n}</span><span class="cr-d">{d}</span></li>' for i,(r,n,d) in enumerate(CREW))+'</ol></div>'

def venue():
    body=phero('The Hall · All access','A hall that changes for every show.','Up to 200 guests, a ceremony room, a breathtaking bridal room, a bar and more than 100 parking spots, on Atlantic Boulevard near I-295.','red-hall','The main hall',[('The Hall',None)])+f'''
<section class="sec"><div class="wrap">{sec_h('Set list','Everything under one roof.','The decor team dresses the room in your colors; the bones of the venue are ready for any kind of night.')}{features()}</div></section>
<section class="sec dark walk"><div class="wrap">{sec_h('Walk the hall','Same room. A new set every night.','Drapes, florals, linens and lighting change completely from one celebration to the next. Tap a photo to see it larger.')}
{gallery_strip(['rose-hall','bar','candles','sequin-table','blue-white'])}</div></section>
<section class="sec arrive"><div class="wrap arrive-grid"><div>{sec_h('Arrivals','Easy for every guest.')}
<ul class="ticks"><li>More than 100 parking spots at the venue</li><li>Wheelchair-accessible entrance, parking lot and restroom</li><li>Close to I-295, with hotels nearby for out-of-town guests</li><li>Wi-Fi throughout</li></ul>
<p class="addr">{ic("pin")}<a href="{DIRS}" target="_blank" rel="noopener">{ADDR}</a></p><div class="ctas">{gbp_link('Open in Google Maps','btn ghost')}<a class="btn ghost" href="contact.html#map">{ic("pin")}<span>Map &amp; hours</span></a></div></div>
<div class="ticket-big"><p class="tb-k">Box office</p><p class="tb-n">200</p><p class="tb-l">guests in the main hall</p><p class="tb-n s">100+</p><p class="tb-l">parking spots</p></div></div></section>
{lightbox()}{cta_band('Come see the hall.','Call or text to set up a walk-through and talk through your colors and vision.',None,'TOUR')}'''
    return page('venue.html','The Hall: Banquet Venue for up to 200 Guests | '+NAME,'Tour Celebrity Events & Banquet Hall in Jacksonville: main banquet hall for up to 200 guests, ceremony room, bridal room, catering room, bar, 100+ parking spots, wheelchair accessible.',body,crumbs=[('The Hall','venue.html')])

def events():
    secs=''
    extra={'weddings':['ivory-throne'],'quinceaneras':['red-lounge'],'celebrations':['teddy-tables'],'corporate':['plum-setting']}
    more={'weddings':('weddings.html','The weddings page'),'quinceaneras':('quinceaneras.html','The quinceañera page')}
    for i,(s,t,sub,txt,ph) in enumerate(EVENTS):
        link=f'<a class="btn ghost" href="{more[s][0]}">{ic("arrow")}<span>{more[s][1]}</span></a>' if s in more else plan_btn('ghost','Plan this event',s)
        secs+=f'''<section class="sec evsec {'alt' if i%2 else ''}" id="{s}"><div class="wrap ev-grid"><div class="ev-ph"><figure class="mframe sm" data-r>{bulbs_frame()}<div class="mscreen">{img(ph)}</div><figcaption class="lboard"><span>Feature {i+1:02d}</span><b>{t}</b></figcaption></figure><figure class="polaroid pin" style="--r:3deg" data-r>{img(extra[s][0],sizes="40vw")}</figure></div>
<div class="ev-tx"><p class="kick"><span class="bulbs" aria-hidden="true"></span>{sub}</p><h2 data-split>{t}</h2><p class="lead">{txt}</p>{EVX[s]}<div class="ctas">{call_btn()}{link}</div></div></div></section>'''
    body=phero('The lineup','Every celebration gets top billing.','Weddings and receptions, quinceañeras and Sweet 16s, milestone birthdays, baby showers and corporate events, all with custom decor and the full crew.','violet-room','Tonight’s lineup',[('Events',None)])+secs+f'''
<section class="sec dark"><div class="wrap">{sec_h('Production schedule','How your event comes together.','From the first call to the last song, in six takes.')}{process()}</div></section>
{cta_band('Which show are we putting on?','Tell us the occasion, the date and the guest count.',None,'ENCORE')}'''
    return page('events.html','Weddings, Quinceañeras, Birthdays & Corporate Events | '+NAME,'Events at Celebrity Events & Banquet Hall, Jacksonville: weddings and receptions, quinceañeras, Sweet 16s, milestone birthdays, baby showers and corporate events for up to 200 guests.',body,crumbs=[('Events','events.html')],ld=[svc_ld(t,txt,'events.html#'+s) for s,t,sub,txt,ph in EVENTS])
EVX={'weddings':'<ul class="ticks"><li>Ceremony room and a breathtaking bridal room</li><li>Reception for up to 200 guests</li><li>Decor in your wedding colors</li></ul>',
'quinceaneras':'<ul class="ticks"><li>Throne and backdrop styled in her colors</li><li>Room for up to 200 family and friends</li><li>Bring your favorite DJ and caterer</li></ul>',
'celebrations':'<ul class="ticks"><li>Milestone birthdays, from Sweet 16 to 50 and beyond</li><li>Baby showers</li><li>Themed centerpieces and custom decor</li></ul>',
'corporate':'<ul class="ticks"><li>Holiday parties, banquets and company celebrations</li><li>Bar, setup and cleanup crews included</li><li>More than 100 parking spots and Wi-Fi</li></ul>'}

def weddings():
    wr=[REVIEWS[0],REVIEWS[2],REVIEWS[3],REVIEWS[4]]
    fq=[FAQ[5],FAQ[0],FAQ[3],FAQ[4],FAQ[1]]
    body=phero('Weddings · Ceremony &amp; reception','Your wedding, beautiful like a story book.','Say “I do” in the ceremony room, get ready in the bridal room, and celebrate with up to 200 guests in a hall dressed in your wedding colors.','ceremony-aisle','The ceremony aisle',[('Events','events.html'),('Weddings',None)])+f'''
<section class="sec"><div class="wrap">{sec_h('Your day, scene by scene','Everything happens in one place.')}
<div class="scenes"><article class="scene" data-r>{img('ivory-throne',sizes="(max-width:700px) 92vw, 33vw")}<h3>Before the aisle</h3><p>A breathtaking bridal room to get ready in, steps from the ceremony.</p></article>
<article class="scene" data-r>{img('cards-table',sizes="(max-width:700px) 92vw, 33vw")}<h3>The ceremony</h3><p>A dedicated ceremony room, so guests never have to drive between venues.</p></article>
<article class="scene" data-r>{img('blush-throne',sizes="(max-width:700px) 92vw, 33vw")}<h3>The reception</h3><p>Up to 200 guests, a sweetheart throne, a bar and a dance floor for the whole night.</p></article></div></div></section>
<section class="sec dark"><div class="wrap">{sec_h('From the couples','Wedding reviews, in their words.')}<div class="clips four">{''.join(review_card(r) for r in wr)}</div><p class="more">{gbp_link(f'Read all {NREV} reviews on Google','btn ghost lt')}</p></div></section>
<section class="sec"><div class="wrap two"><div>{sec_h('Every package','The crew comes with it.')}{credits_block()}</div><div>{sec_h('Wedding FAQ','Good to know.')}{faq_list(fq)}</div></div></section>
{cta_band('Let’s set your date.','Tell us your wedding date, guest count and colors.','table-number','I DO')}'''
    return page('weddings.html','Wedding Venue in Jacksonville, FL: Ceremony & Reception | '+NAME,'Wedding ceremonies and receptions for up to 200 guests at Celebrity Events & Banquet Hall in Jacksonville: ceremony room, bridal room, custom decor in your colors, full crew with every package.',body,crumbs=[('Events','events.html'),('Weddings','weddings.html')],ld=[svc_ld('Wedding ceremonies and receptions','Ceremony room, bridal room and reception hall for up to 200 guests with custom decor and a full event crew.','weddings.html'),faq_ld(fq)])

def quince():
    body=phero('Quinceañeras · Sweet 16s','Her night. Her colors. Her grand entrance.','A throne, a backdrop and a hall dressed in the colors she picks, for up to 200 family and friends. Bring the DJ and the caterer you love, and the crew handles the rest.','pink-throne','The throne',[('Events','events.html'),('Quinceañeras & Sweet 16s',None)])+f'''
<section class="sec"><div class="wrap">{sec_h('Pick her colors','Every quinceañera gets her own set.','The decor team tailors custom decor to her colors and vision. A few sets from the hall:')}
<div class="scenes"><article class="scene" data-r>{img('red-lounge',sizes="(max-width:700px) 92vw, 33vw")}<h3>Red &amp; gold</h3><p>Red roses, gold shelving and a blush throne on the red carpet.</p></article>
<article class="scene" data-r>{img('blue-arch',sizes="(max-width:700px) 92vw, 33vw")}<h3>Royal blue &amp; silver</h3><p>A crystal-lit arch and a winter-white throne.</p></article>
<article class="scene" data-r>{img('gold-night',sizes="(max-width:700px) 92vw, 33vw")}<h3>Golden night</h3><p>Warm light, glowing moons and a throne at center stage.</p></article></div></div></section>
<section class="sec dark"><div class="wrap two"><div>{sec_h('Every package','Starring the birthday girl.')}{credits_block()}</div><div>{sec_h('Good to know','For the family planning it.')}{faq_list([FAQ[0],FAQ[3],FAQ[4],FAQ[2],FAQ[6]])}</div></div></section>
{cta_band('Let’s plan her night.','Tell us the date, her colors and how many guests are coming.','violet-room','QUINCE')}'''
    return page('quinceaneras.html','Quinceañera & Sweet 16 Venue in Jacksonville | '+NAME,'Quinceañeras and Sweet 16 celebrations at Celebrity Events & Banquet Hall, Jacksonville: throne backdrops, custom decor in her colors, up to 200 guests, open vendor policy and full crew.',body,crumbs=[('Events','events.html'),('Quinceañeras & Sweet 16s','quinceaneras.html')],ld=[svc_ld('Quinceañeras and Sweet 16 celebrations','Quinceañera and Sweet 16 parties for up to 200 guests with custom decor, throne backdrops and a full event crew.','quinceaneras.html'),faq_ld([FAQ[0],FAQ[3],FAQ[4],FAQ[2],FAQ[6]])])

def packages():
    body=phero('Box office','Three packages. One full crew.','Every package comes with a dedicated Banquet Manager, a creative Decor Team, an enthusiastic Bartender, a reliable Setup Crew and a thorough Cleanup Crew.','plum-setting','Every package',[('Packages',None)])+f'''
<section class="sec"><div class="wrap two">
<div>{sec_h('The credits','Who works your event.')}{credits_block()}</div>
<div>{sec_h('Three packages','Pick the one that fits.','There are three packages to fit different events and budgets. Ask for the pricing guide and we’ll send the details for your date.')}
<div class="pguide"><div class="pg-row"><span class="pg-n">I</span><span class="pg-n">II</span><span class="pg-n">III</span></div><p class="pg-t">Pricing guide</p><p>Call or text with your date, occasion and guest count, and the team will walk you through all three.</p><div class="ctas">{call_btn()}<a class="btn ghost" href="{SMS}?&amp;body={'Hi! Could you send me the pricing guide for Celebrity Events %26 Banquet Hall?'.replace(' ','%20')}">{ic("chat")}<span>Text for the guide</span></a></div></div>
<div class="vendor"><h3>{ic("chef")} Open vendor policy</h3><p>No party rocks without great food and a DJ to get everyone dancing. Bring your favorite vendors, or ask the team for their top picks. Outside catering is welcome, and there’s an equipped catering room.</p></div></div></div></section>
<section class="sec dark"><div class="wrap">{sec_h('Production schedule','How it works.')}{process()}</div></section>
<section class="sec"><div class="wrap">{sec_h('On set','A few of the details.')}{gallery_strip(['bar','plum-table','sequin-table','emerald-table'])}</div></section>
{lightbox()}{cta_band('Ready for the pricing guide?','Call or text and we’ll send the details for your date.',None,'BOX OFFICE')}'''
    return page('packages.html','Event Packages & Pricing Guide | '+NAME,'Three event packages at Celebrity Events & Banquet Hall in Jacksonville. Every package includes a Banquet Manager, Decor Team, Bartender, Setup Crew and Cleanup Crew. Open vendor policy.',body,crumbs=[('Packages','packages.html')],ld=[svc_ld('Event packages','Three event packages; each includes a dedicated Banquet Manager, Decor Team, Bartender, Setup Crew and Cleanup Crew.','packages.html')])

GAL=[('blush','blush-throne'),('blush','pink-throne'),('blush','blush-long-table'),('blush','cards-table'),('blush','violet-room'),('blue','blue-arch'),('blue','blue-room'),('blue','blue-white'),('blue','guestbook'),
('red','red-lounge'),('red','red-hall'),('red','red-table'),('red','amber-hall'),('red','amber-tables'),('ivory','ivory-throne'),('ivory','ceremony-aisle'),('ivory','rose-hall'),('ivory','teddy-tables'),('ivory','candles'),
('plum','plum-table'),('plum','plum-setting'),('plum','table-number'),('plum','sequin-table'),('plum','bar'),('emerald','emerald-hall'),('emerald','emerald-table'),('emerald','gold-night')]
def gallery():
    chips='<button type="button" class="fchip" aria-pressed="true" data-f="all">All sets</button>'+''.join(f'<button type="button" class="fchip c-{k}" aria-pressed="false" data-f="{k}"><i aria-hidden="true"></i>{l}</button>' for k,l,_ in SETS)
    items=''.join(f'<li class="wall-i" data-k="{k}"><button type="button" class="lbx" data-full="assets/img/{n}.webp" aria-label="View larger: {e(ALT[n])}">{img(n,sizes="(max-width:700px) 50vw, 25vw")}</button></li>' for k,n in GAL)
    body=gphero('Step &amp; repeat','The photo wall.','Real sets from real celebrations at the hall. Filter by color story, then tap any photo to see it larger.',[('Gallery',None)])+f'''
<section class="sec"><div class="wrap"><div class="fchips" role="group" aria-label="Filter by color story">{chips}</div><ul class="wall">{items}</ul></div></section>
{lightbox()}{cta_band('Picture your colors here.','Tell us your palette and the date, and the decor team will take it from there.',None,'ACTION')}'''
    return page('gallery.html','Photo Gallery: Wedding & Party Decor | '+NAME,'Photos of weddings, quinceañeras and parties at Celebrity Events & Banquet Hall in Jacksonville: blush, royal blue, red and gold, ivory, plum and emerald sets.',body,crumbs=[('Gallery','gallery.html')])

def reviews():
    chips=[('Helpful staff',17),('Accommodating staff',5),('Easy to talk to owners',2),('Photo booth',2)]
    body=phero('The reviews are in','Rated 4.6 by the people who celebrated here.','Weddings, receptions and milestone birthdays, in the guests’ own words.','blush-long-table','Rave reviews',[('Reviews',None)],extra=f'<div class="vip">{rating_chip("lt")}</div>')+f'''
<section class="sec"><div class="wrap"><div class="score"><div class="sc-big"><p class="sc-n">{RATING}</p>{stars(RATING,'xl')}<p>{NREV} Google reviews</p>{gbp_link('Read them all on Google','btn tk')}</div>
<div class="sc-tx"><h2>What guests mention most</h2><ul class="topics">{''.join(f'<li><b>{t}</b><span>{n} reviews</span></li>' for t,n in chips)}</ul>
<div class="snips">{''.join(f'<p>“{s}”</p>' for s in SNIPPETS)}</div></div></div></div></section>
<section class="sec dark"><div class="wrap"><div class="clips four">{''.join(review_card(r) for r in REVIEWS)}</div><p class="more">{gbp_link(f'See all {NREV} reviews on our Google Business Profile','btn ghost lt')}</p></div></section>
{cta_band('Your review could be next.','Book your walk-through and start planning.',None,'ENCORE')}'''
    return page('reviews.html',f'Reviews: Rated {RATING} on Google | '+NAME,f'Read Google reviews of Celebrity Events & Banquet Hall in Jacksonville: rated {RATING} from {NREV} reviews for weddings, receptions and birthday celebrations.',body,crumbs=[('Reviews','reviews.html')])

def faq():
    body=phero('Q &amp; A','Questions, answered.','Capacity, packages, vendors, parking and more. Still wondering? Call or text.','candles','Q &amp; A',[('FAQ',None)])+f'''
<section class="sec"><div class="wrap narrow">{faq_list(FAQ)}</div></section>{cta_band('Ask us anything.','Call, text or email. The office is open seven days a week.',None,'Q&amp;A')}'''
    return page('faq.html','FAQ: Capacity, Packages, Vendors & Parking | '+NAME,'Answers about Celebrity Events & Banquet Hall in Jacksonville: up to 200 guests, three packages, open vendor policy, ceremony and bridal rooms, 100+ parking spots, accessibility.',body,crumbs=[('FAQ','faq.html')],ld=[faq_ld(FAQ)])

def contact():
    evopts=[('wedding','Wedding'),('reception','Reception'),('quinceanera','Quinceañera'),('sweet16','Sweet 16'),('birthday','Birthday'),('babyshower','Baby shower'),('corporate','Corporate event'),('other','Something else')]
    days=''.join(f'<li data-day="{i}"><span class="hd">{d[:3]}</span><span class="hbar" style="--o:{(int(o[:2])-8)/10};--c:{(int(c[:2])-8)/10}"><i></i></span><span class="ht">{"9–5" if o=="09:00" else "10–5"}</span></li>' for i,(d,o,c) in enumerate(HOURS))
    body=phero('Casting call','Let’s put your name in lights.','Call, text or email. Or fill in the planner below and send it as a text or email in one tap.','blue-arch','Your premiere',[('Contact',None)])+f'''
<section class="sec" id="planner"><div class="wrap plan-grid">
<form class="planner" data-planner novalidate><p class="kick"><span class="bulbs" aria-hidden="true"></span>The planner</p><h2>Tell us about your event</h2>
<fieldset><legend>What are we celebrating?</legend><div class="evchips">{''.join(f'<label><input type="radio" name="event" value="{l}" data-k="{k}"{" checked" if i==0 else ""}><span>{l}</span></label>' for i,(k,l) in enumerate(evopts))}</div></fieldset>
<div class="frow"><label>Event date<input type="date" name="date"></label><label>Your name<input type="text" name="name" autocomplete="name"></label></div>
<label class="guests">Guests: <output name="gout">100</output><input type="range" name="guests" min="10" max="200" step="10" value="100"></label>
<label>Your colors or theme<input type="text" name="colors" placeholder="e.g. blush and gold"></label>
<label>Anything else?<textarea name="msg" rows="3"></textarea></label>
<div class="script"><p class="sc-h">Your message</p><p class="sc-b" data-out></p></div>
<div class="ctas"><a class="btn tk" data-send="sms" href="{SMS}">{ic("chat")}<span>Text it to {TEXT}</span></a><a class="btn ghost" data-send="mail" href="mailto:{EMAIL}">{ic("mail")}<span>Email it</span></a><a class="btn ghost" href="{TEL}">{ic("phone")}<span>Or call {PHONE}</span></a></div>
<p class="fine">Opens your phone’s messages or email app with the details filled in. Nothing is sent until you hit send.</p></form>
<div class="cards"><div class="ccard"><h3>{ic("phone")} Call</h3><p><a href="{TEL}">{PHONE}</a></p></div><div class="ccard"><h3>{ic("chat")} Text</h3><p><a href="{SMS}">{TEXT}</a></p></div><div class="ccard"><h3>{ic("mail")} Email</h3><p><a href="mailto:{EMAIL}">{EMAIL}</a></p></div>
<div class="ccard"><h3>{ic("pin")} Visit</h3><p><a href="{DIRS}" target="_blank" rel="noopener">{STREET}<br>{CITY}, {REGION} {ZIP}</a></p><p>{gbp_link('Google Business Profile')}</p></div>
<div class="ccard hours"><h3>{ic("clock")} Office hours</h3>{status()}<ul class="hchart" aria-label="Office hours: Monday to Friday 9 AM to 5 PM, Saturday 10 AM to 5 PM, Sunday 9 AM to 5 PM">{days}</ul></div></div></div></section>
<section class="sec dark" id="map"><div class="wrap">{sec_h('Find the red carpet','On Atlantic Boulevard, near I-295.')}<div class="mapbox"><iframe title="Map: {e(NAME)}" src="{MAP_EMBED}" loading="lazy" referrerpolicy="no-referrer-when-downgrade"></iframe></div>
<div class="map-under"><p>{ic("pin")}{ADDR}</p><div class="ctas">{gbp_link('Open our Google Business Profile','btn ghost lt')}<a class="btn ghost lt" href="{DIRS}" target="_blank" rel="noopener">{ic("arrow")}<span>Directions</span></a>{rating_chip('lt')}</div></div></div></section>'''
    return page('contact.html','Contact & Plan Your Event | '+NAME,f'Contact Celebrity Events & Banquet Hall, {ADDR}. Call {PHONE}, text {TEXT} or email {EMAIL}. Office open 7 days.',body,crumbs=[('Contact','contact.html')])

def notfound():
    body=f'''<section class="phero gp nf"><div class="curtain l" aria-hidden="true"></div><div class="curtain r" aria-hidden="true"></div><div class="wrap phero-in one"><div class="phero-tx">
<div class="clapper big" aria-hidden="true"><span class="clap-top"></span><span class="clap-body"><b>CUT!</b><i>Take 404</i></span></div>
<h1>Cut! That scene didn’t make the final edit.</h1><p class="lead">The page you’re looking for isn’t here. Head back to the main stage.</p><div class="ctas"><a class="btn tk" href="index.html">{ic("arrow")}<span>Back to the main stage</span></a>{call_btn('ghost lt')}</div></div></div></section>'''
    return page('404.html','Page not found | '+NAME,'This page could not be found.',body)
