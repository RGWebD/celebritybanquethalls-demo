"""Their own CE Banquet Hall logo (Wix, 500px) -> recoloured cut-outs + favicons."""
from PIL import Image, ImageDraw, ImageFilter, ImageOps
from pathlib import Path
R=Path(__file__).parent.parent/'raw'; B=Path(__file__).parent/'brand'
src=Image.open(R/'w_5e4225_d44c4c2f729444ebbd952c5c8bacd26d~mv2.png').convert('RGBA')
bg=Image.new('RGBA',src.size,'white'); bg.alpha_composite(src); g=ImageOps.grayscale(bg)
a=g.point(lambda v: max(0,min(255,int((235-v)*255/200))))
bb=a.getbbox(); a=a.crop(bb); print('bbox',bb,a.size)
up=a.resize((a.width*3,a.height*3),Image.LANCZOS)
def col(c,al=up):
    im=Image.new('RGBA',al.size,c); im.putalpha(al); return im
col((233,201,126)).save(B/'logo-gold.png'); col((22,11,31)).save(B/'logo-ink.png'); col((251,245,236)).save(B/'logo-ivory.png')
# monogram only (top part, above "BANQUET HALL")
rows=[sum(1 for x in range(a.width) if a.getpixel((x,y))>60) for y in range(a.height)]
print(rows[::10])
gold=Image.open(B/'logo-gold.png'); mono=gold.crop((0,0,gold.width,805)); mono=mono.crop(mono.getbbox())
S=1024; fav=Image.new('RGBA',(S,S),(0,0,0,0)); d=ImageDraw.Draw(fav)
d.ellipse((8,8,S-8,S-8),fill=(22,11,31,255)); d.ellipse((40,40,S-40,S-40),outline=(233,201,126,255),width=22)
m=mono.copy(); m.thumbnail((600,600),Image.LANCZOS); fav.alpha_composite(m,((S-m.width)//2,(S-m.height)//2+10))
for sz in (512,180,32): fav.resize((sz,sz),Image.LANCZOS).save(B/f'fav-{sz}.png')
fav.resize((256,256),Image.LANCZOS).save(B/'favicon.ico',sizes=[(16,16),(32,32),(48,48),(256,256)])
# compact header/footer logo
for n in ('gold','ivory','ink'):
    im=Image.open(B/f'logo-{n}.png'); im.thumbnail((300,320),Image.LANCZOS); im.save(B/f'logo-{n}-sm.png',optimize=True)
print('fav ok')
