from shell import *
def marquee_prop():
    slides=[]; chips=[]
    for i,(k,label,imgs) in enumerate(SETS):
        n=imgs[0]
        slides.append(f'<div class="slide{" on" if i==0 else ""}" data-i="{i}"{"" if i==0 else " aria-hidden=\"true\""}>{pic(n,ALT[n],eager=(i==0),sizes="(max-width:900px) 92vw, 640px")}</div>')
        chips.append(f'<button type="button" class="setchip c-{k}" data-go="{i}" aria-pressed="{"true" if i==0 else "false"}"><i aria-hidden="true"></i>{label}</button>')
    return f'''<figure class="mframe hero-prop" role="region" aria-roledescription="carousel" aria-label="Now showing: event sets styled at the hall">
<div class="msign" aria-hidden="true">{''.join(f'<span style="--i:{i}">{c}</span>' for i,c in enumerate('CELEBRITY'))}</div>
{bulbs_frame()}<div class="mscreen">{''.join(slides)}<span class="flash" aria-hidden="true"></span></div>
<figcaption class="lboard"><span>Now showing</span><b aria-live="polite" data-cap>{SETS[0][1]}</b><span class="mctl"><button type="button" class="mprev" aria-label="Previous set">‹</button><button type="button" class="mnext" aria-label="Next set">›</button></span></figcaption>
<div class="setchips" role="group" aria-label="Pick a color story">{''.join(chips)}</div></figure>'''
def odo(val,label,sub=''):
    digs=''.join(f'<span class="od-c"><span class="od-s" style="--d:{c}">0123456789</span></span>' if c.isdigit() else f'<span class="od-x">{c}</span>' for c in val)
    return f'<div class="box"><p class="odo" aria-hidden="true">{digs}</p><p class="sr">{val}</p><p class="box-l">{label}</p><p class="box-s">{sub}</p></div>'
NUM={'weddings':'0001','quinceaneras':'0015','celebrations':'0050','corporate':'0200'}
def ticket(slug,title,sub,txt,photo,href):
    return f'''<a class="ticket" href="{href}" data-tilt><span class="t-img">{img(photo,sizes="(max-width:700px) 92vw, 25vw")}</span><span class="t-body"><span class="t-adm">Admit one · {sub}</span><span class="t-h">{title}</span><span class="t-p">{txt}</span><span class="t-go">See the {title.split(" ")[0].lower()} page {ic("arrow")}</span></span><span class="t-stub" aria-hidden="true"><b>CE</b><i>№ {NUM[slug]}</i></span></a>'''
def home():
    evs=''.join(ticket(s,t,sub,txt,ph,'weddings.html' if s=='weddings' else 'quinceaneras.html' if s=='quinceaneras' else f'events.html#{s}') for s,t,sub,txt,ph in EVENTS)
    crew=''.join(f'<li style="--i:{i}"><span class="cr-role">{r}</span><span class="cr-dots" aria-hidden="true"></span><span class="cr-name">{n}</span></li>' for i,(r,n,_) in enumerate(CREW))
    revs=''.join(review_card(r,short=True,cls=f'tilt{i}') for i,r in enumerate([REVIEWS[1],REVIEWS[0],REVIEWS[3]]))
    tick=' <i>✦</i> '.join(['Weddings','Quinceañeras','Sweet 16s','Receptions','Milestone birthdays','Baby showers','Corporate events','Ceremonies'])
    body=f'''
<section class="hero"><div class="curtain l" aria-hidden="true"></div><div class="curtain r" aria-hidden="true"></div><span class="spot s1" aria-hidden="true"></span><span class="spot s2" aria-hidden="true"></span><canvas class="glitter" aria-hidden="true"></canvas>
<div class="wrap hero-in"><div class="hero-tx">
<p class="kick lt"><span class="bulbs" aria-hidden="true"></span>Jacksonville’s red-carpet banquet hall</p>
<h1><span class="sr">{NAME}: wedding and event banquet hall in Jacksonville, Florida for up to 200 guests.</span><span aria-hidden="true" class="h1v"><span class="w1">Your name</span> <span class="w2">in <em>lights.</em></span></span></h1>
<p class="lead">Weddings, quinceañeras, Sweet 16s and every milestone in between — in a hall for up to 200 guests, styled in your colors by a team that handles it all. Tonight, you’re the celebrity.</p>
<div class="ctas">{call_btn('xl')}{text_btn('ghost lt xl','Text '+TEXT)}</div>
<div class="vip">{rating_chip('lt')}<span class="vip-sep" aria-hidden="true"></span>{status()}</div></div>
{marquee_prop()}</div></section>
<div class="ticker" aria-label="Events we host"><div class="ticker-in"><p>{tick} <i>✦</i> </p><p aria-hidden="true">{tick} <i>✦</i> </p></div></div>
<section class="sec lineup"><div class="wrap">{sec_h('The lineup','One hall. Every kind of celebration.','Custom decor tailored to your colors and vision, for the day you’ve been dreaming about.')}
<div class="tickets">{evs}</div></div></section>
<section class="sec dark credits-sec"><div class="wrap credits-grid">
<div class="credits-tx">{sec_h('The credits','A full crew with every package.','All packages come with the same five-star cast behind the scenes, so the only thing you have to do is walk in.')}
<div class="ctas">{plan_btn('tk','See the packages').replace('contact.html#planner','packages.html')}</div></div>
<div class="credits" data-credits><p class="cr-title">Starring</p><p class="cr-star">You <span>&amp;</span> your guests</p><p class="cr-with">with</p><ol class="cr-list">{crew}</ol><p class="cr-end">At {NAME}</p></div>
</div></section>
<section class="sec boxoffice"><div class="wrap">{sec_h('Box office','The numbers behind the night.')}
<div class="boxes">{odo('200','Guests','in the main banquet hall')}{odo('100+','Parking spots','right at the venue')}{odo(str(RATING),'Google rating','from '+str(NREV)+' reviews')}{odo('3','Packages','each with the full crew')}{odo(str(SINCE),'Celebrating since','weddings to quinceañeras')}</div></div></section>
<section class="sec raves"><div class="wrap">{sec_h('Rave reviews','The reviews are in.')}
<div class="rave-top">{rating_chip()}<a class="gbp-txt" href="{GBP}" target="_blank" rel="noopener">{ic("g")}Read all {NREV} on Google</a></div>
<div class="clips">{revs}</div><p class="more"><a class="btn ghost" href="reviews.html">{ic("star")}<span>More reviews</span></a></p></div></section>
<section class="sec backstage"><div class="wrap">{sec_h('Backstage pass','Take the tour before the big night.')}
<div class="passes">
<a class="pass" href="venue.html"><span class="p-img">{img('amber-hall',sizes="(max-width:700px) 92vw, 33vw")}</span><span class="p-tag">Access · All areas</span><span class="p-h">The Hall</span><span class="p-t">Ceremony room, bridal room, bar and parking for 100+.</span></a>
<a class="pass" href="packages.html"><span class="p-img">{img('table-number',sizes="(max-width:700px) 92vw, 33vw")}</span><span class="p-tag">Access · Box office</span><span class="p-h">Packages</span><span class="p-t">Three packages, one full crew, and an open vendor policy.</span></a>
<a class="pass" href="gallery.html"><span class="p-img">{img('guestbook',sizes="(max-width:700px) 92vw, 33vw")}</span><span class="p-tag">Access · Photo wall</span><span class="p-h">Gallery</span><span class="p-t">Blush, royal blue, red, ivory, plum and emerald sets.</span></a>
</div></div></section>
{cta_band('Your premiere awaits.','Tell us the date, the occasion and the guest count. We’ll set the stage.','amber-tables')}'''
    faq_ld=None
    return page('index.html',f'{NAME} | Wedding & Event Venue in Jacksonville, FL','Jacksonville banquet hall for weddings, quinceañeras, Sweet 16s, birthdays, baby showers and corporate events. Up to 200 guests, custom decor, full crew in every package. Rated 4.6 on Google.',body,home=True)
