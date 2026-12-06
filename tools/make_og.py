"""Regenerates og-image.jpg and the icon set from the brand palette.
Run: python3 tools/make_og.py <path-to-hero.jpg>  (needs Pillow + Noto Sans variable font)."""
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
d.rounded_rectangle((70,66,134,130),radius=16,fill=(247,243,238)); d.text((102,99),'M',font=font(42),fill=(25,55,46),anchor='mm')
d.text((152,99),'MOVANA',font=font(38),fill='white',anchor='lm')
d.text((70,300),'Move Together.',font=font(80),fill='white',anchor='ls')
d.text((70,392),'Live Better.',font=font(80),fill=(240,230,221),anchor='ls')
d.rectangle((72,430,152,434),fill=(229,130,50))
d.text((72,484),'Professionally guided community',font=font(27,400),fill=(235,240,232),anchor='ls')
d.text((72,520),'fitness, right where you live.',font=font(27,400),fill=(235,240,232),anchor='ls')
d.text((72,584),'Launching at Corona Optus, Gurugram',font=font(23,500),fill=(184,201,175),anchor='ls')
c.save('images/og-image.jpg','JPEG',quality=86,optimize=True,progressive=True)
def icon(size,radius=0.22):
    S=size*4; im=Image.new('RGBA',(S,S),(0,0,0,0)); d=ImageDraw.Draw(im)
    d.rounded_rectangle((0,0,S-1,S-1),radius=int(S*radius),fill=(25,55,46,255))
    d.text((S/2,S/2-S*0.02),'M',font=font(int(S*0.60)),fill=(247,243,238,255),anchor='mm')
    d.rectangle((S*0.34,S*0.79,S*0.66,S*0.815),fill=(229,130,50,255))
    return im.resize((size,size),Image.LANCZOS)
def flat(size):
    i=icon(size,0); return Image.alpha_composite(Image.new('RGBA',(size,size),(25,55,46,255)),i).convert('RGB')
icon(32).save('favicon-32.png'); icon(64).save('favicon.ico',sizes=[(16,16),(32,32),(48,48),(64,64)])
flat(180).save('apple-touch-icon.png'); flat(192).save('images/icon-192.png'); flat(512).save('images/icon-512.png')
