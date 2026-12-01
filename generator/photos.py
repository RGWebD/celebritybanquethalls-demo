"""Process raw photos -> img/*.webp (+ -sm). Sources in ../notes.md. Run once."""
from PIL import Image, ImageFilter, ImageDraw
from pathlib import Path
R=Path(__file__).parent.parent/'raw'; O=Path(__file__).parent/'img'
MAP={'blush-throne':'g04.jpg','ivory-throne':'g12.jpg','ceremony-aisle':'g21.jpg','plum-table':'g16.jpg','plum-setting':'g19.jpg',
'table-number':'g27.jpg','bar':'g14.jpg','emerald-hall':'w_5e4225_35a505ec7afe4815b36e8b6ec9496a67~mv2.jpg','pink-throne':'w_5e4225_24c70d7e511c4fbdb42619b90dbd4d02~mv2.jpg',
'blue-arch':'g07.jpg','guestbook':'g02.jpg','rose-hall':'g03.jpg','teddy-tables':'g05.jpg','blush-long-table':'g06.jpg','amber-hall':'g10.jpg','amber-tables':'g17.jpg',
'candles':'g18.jpg','emerald-table':'g11.jpg','cards-table':'g24.jpg','violet-room':'e_4713610.jpg','red-table':'e_4713613.jpg','red-hall':'e_4713614.jpg',
'red-lounge':'e_4713615.jpg','blue-room':'e_4713616.jpg','sequin-table':'e_4713618.jpg','gold-night':'e_4713620.jpg','blue-white':'e_4713621.jpg'}
def blur_box(im,box,rad=26,feather=18):
    x0,y0,x1,y1=box; pad=feather*2
    reg=im.crop((x0-pad,y0-pad,x1+pad,y1+pad)).filter(ImageFilter.GaussianBlur(rad)).filter(ImageFilter.GaussianBlur(rad))
    m=Image.new('L',reg.size,0); ImageDraw.Draw(m).rounded_rectangle((pad,pad,reg.size[0]-pad,reg.size[1]-pad),radius=14,fill=255)
    m=m.filter(ImageFilter.GaussianBlur(feather)); im.paste(reg,(x0-pad,y0-pad),m)
for n,f in MAP.items():
    im=Image.open(R/f).convert('RGB')
    if n=='guestbook':  # children's photos on the easel boards
        s=im.width/1024
        blur_box(im,(int(650*s),int(148*s),int(846*s),int(402*s)),rad=30)
        blur_box(im,(int(866*s),int(200*s),im.width-2,int(392*s)),rad=30)
    w=min(2000,im.width); big=im.resize((w,round(im.height*w/im.width)),Image.LANCZOS) if w!=im.width else im
    big.save(O/f'{n}.webp',quality=80,method=6)
    sm=im.copy(); sm.thumbnail((900,900*3),Image.LANCZOS); sm.save(O/f'{n}-sm.webp',quality=78,method=6)
    print(n,big.size,sm.size)
