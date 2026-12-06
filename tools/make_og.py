"""Regenerates the 1200x630 og-image.jpg from a hero photo + the real brand mark (images/logo-192.png).
Run: python3 tools/make_og.py <path-to-hero.jpg>  (needs Pillow + a variable sans font; edit FONT below).
Favicon / apple-touch-icon / icon-192/512 / logo-*.png are cut from assets/movana-icon.jpg (the V2 brand mark)."""
import sys
from PIL import Image, ImageDraw, ImageFont
FONT='/usr/share/fonts/truetype/sand-box/google/Noto Sans/NotoSans-VariableFont_wdth,wght.ttf'
def font(sz,w=700):
    f=ImageFont.truetype(FONT,sz)
    axes=f.get_variation_axes()
    vals=[]
    for a in axes:
        n=a['name'] if isinstance(a['name'],str) else a['name'].decode()
        vals.append(w if 'eight' in n else 100)
    f.set_variation_by_axes(vals); return f
src=sys.argv[1]
hero=Image.open(src).convert('RGB'); w,h=hero.size
th=int(w*630/1200); top=int((h-th)/2)
c=hero.crop((0,top,w,top+th)).resize((1200,630),Image.LANCZOS).convert('RGBA')
ov=Image.new('RGBA',(1200,630)); d=ImageDraw.Draw(ov)
for x in range(1200):
    a=int(max(0,min(1,1.15-x/820))*245)
    d.line([(x,0),(x,630)],fill=(25,55,46,a))
c=Image.alpha_composite(c,ov).convert('RGB'); d=ImageDraw.Draw(c)
logo=Image.open('images/logo-192.png').convert('RGBA').resize((68,68),Image.LANCZOS); c.paste(logo,(70,62),logo)
d.text((158,97),'MOVANA',font=font(36,800),fill='white',anchor='lm')
d.text((70,300),'Move Together.',font=font(80),fill='white',anchor='ls')
d.text((70,392),'Live Better.',font=font(80),fill=(240,230,221),anchor='ls')
d.rectangle((72,430,152,434),fill=(229,130,50))
d.text((72,484),'Professionally guided community',font=font(27,400),fill=(235,240,232),anchor='ls')
d.text((72,520),'fitness, right where you live.',font=font(27,400),fill=(235,240,232),anchor='ls')
d.text((72,584),'Now introducing MOVANA to residential communities',font=font(23,500),fill=(184,201,175),anchor='ls')
c.save('images/og-image.jpg','JPEG',quality=86,optimize=True,progressive=True)
