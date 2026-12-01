#!/usr/bin/env python3
"""Static site generator: Celebrity Events & Banquet Hall demo (RGWebD). Facts + sources: data.py / notes.md.
Usage: python3 build.py [outdir]"""
import shutil, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageFilter
GEN=Path(__file__).parent; sys.path.insert(0,str(GEN))
from common import *
from p_home import home
from p_rest import venue, events, weddings, quince, packages, gallery, reviews, faq, contact, notfound
OUT=Path(sys.argv[1]) if len(sys.argv)>1 else GEN.parent/'site'
if OUT.exists():
    for p in OUT.iterdir():
        if p.name=='.git': continue
        shutil.rmtree(p) if p.is_dir() else p.unlink()
OUT.mkdir(exist_ok=True)
A=OUT/'assets'; (A/'img').mkdir(parents=True)
for f in (GEN/'img').glob('*.webp'): shutil.copy(f,A/'img'/f.name)
(A/'styles.css').write_text(''.join((GEN/'src'/n).read_text()+'\n' for n in ['s1.css','s2.css','s3.css','s4.css']))
shutil.copy(GEN/'src'/'script.js',A/'script.js')
for f in ['logo-gold-sm.png','logo-ivory-sm.png','logo-ink-sm.png','fav-32.png']: shutil.copy(GEN/'brand'/f,A/f)
shutil.copy(GEN/'brand'/'favicon.ico',OUT/'favicon.ico'); shutil.copy(GEN/'brand'/'fav-180.png',OUT/'apple-touch-icon.png'); shutil.copy(GEN/'brand'/'fav-512.png',A/'icon-512.png')
# OG image
og=Image.new('RGB',(1200,630),(22,11,31)); ph=Image.open(GEN/'img'/'blush-throne.webp').convert('RGB')
W,H=ph.size; cw=int(H*560/630); ph=ph.crop(((W-cw)//2,0,(W-cw)//2+cw,H)).resize((560,630),Image.LANCZOS); og.paste(ph,(640,0))
g=Image.new('L',(120,630)); [g.putpixel((x,y),int(255*(1-x/119))) for x in range(120) for y in range(630)]
og.paste(Image.new('RGB',(120,630),(22,11,31)),(640,0),g)
dr=ImageDraw.Draw(og); SF='/usr/share/fonts/truetype/sand-box/google/'
def tf(path,sz):
    try: return ImageFont.truetype(SF+path,sz)
    except Exception: return ImageFont.load_default()
lg=Image.open(GEN/'brand'/'logo-gold.png'); lg.thumbnail((150,160)); og.paste(lg,(60,50),lg)
fL=tf('Limelight/Limelight-Regular.ttf',64); fS=tf('Jost/Jost-VariableFont_wght.ttf',28)
dr.text((60,240),'CELEBRITY EVENTS',font=fL,fill=(247,227,176)); dr.text((62,318),'& BANQUET HALL',font=tf('Limelight/Limelight-Regular.ttf',38),fill=(233,201,126))
dr.text((62,400),'Weddings · Quinceañeras · Sweet 16s · Celebrations',font=fS,fill=(240,230,220)); dr.text((62,444),'Up to 200 guests · Jacksonville, FL',font=fS,fill=(240,230,220))
dr.text((62,510),f'★ {RATING} on Google · {PHONE}',font=fS,fill=(233,201,126))
og.save(A/'og-image.jpg',quality=86)
pages={'index.html':home(),'venue.html':venue(),'events.html':events(),'weddings.html':weddings(),'quinceaneras.html':quince(),'packages.html':packages(),'gallery.html':gallery(),'reviews.html':reviews(),'faq.html':faq(),'contact.html':contact(),'404.html':notfound()}
for n,h in pages.items():
    if n=='404.html':
        import re
        h=re.sub(r'(href|src)="(?!https?:|#|mailto:|tel:|sms:|data:|/)([^"]+)"',lambda m:f'{m.group(1)}="{REPO}{m.group(2)}"',h)
    (OUT/n).write_text(h)
(OUT/'robots.txt').write_text('User-agent: *\nAllow: /\n# Design preview: every page carries noindex.\nSitemap: '+BASE+'sitemap.xml\n')
(OUT/'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join(f'<url><loc>{BASE}{"" if n=="index.html" else n}</loc></url>' for n in pages if n!='404.html')+'</urlset>\n')
(OUT/'llms.txt').write_text(f'''# {NAME}
> Wedding and event banquet hall in Jacksonville, Florida. Hosts weddings and receptions, quinceañeras, Sweet 16s, milestone birthdays, baby showers and corporate events for up to 200 guests, with custom decor tailored to each client's colors. Design preview by RGWebD (not the official website).

- Address: {ADDR} (Atlantic Boulevard near I-295, Sandalwood area)
- Phone: {PHONE} · Text: {TEXT} · Email: {EMAIL}
- Office hours: Monday–Friday 9 AM–5 PM, Saturday 10 AM–5 PM, Sunday 9 AM–5 PM
- Google rating: {RATING} from {NREV} reviews
- Google Business Profile: {GBP}
- Facebook: {FB}
- Capacity: up to 200 guests in the main banquet hall
- Spaces: main banquet hall, ceremony room, bridal room, grand foyer, equipped catering room, bar
- Parking: more than 100 spots on site · Wheelchair-accessible entrance, parking lot and restroom · Wi-Fi
- Packages: three packages; every package includes a dedicated Banquet Manager, Decor Team, Bartender, Setup Crew and Cleanup Crew. Pricing guide on request.
- Open vendor policy: outside caterers and DJs welcome
- Celebrating events since 2000

## Pages
''' + '\n'.join(f'- [{t}]({BASE}{"" if n=="index.html" else n})' for n,t in [('index.html','Home'),('venue.html','The Hall: spaces, parking, accessibility'),('events.html','Events: weddings, quinceañeras, birthdays, baby showers, corporate'),('weddings.html','Weddings: ceremony and reception'),('quinceaneras.html','Quinceañeras and Sweet 16s'),('packages.html','Packages and what every package includes'),('gallery.html','Photo gallery'),('reviews.html','Google reviews'),('faq.html','FAQ'),('contact.html','Contact, hours, map and event planner')])+'\n')
print('built',len(pages),'pages ->',OUT)
