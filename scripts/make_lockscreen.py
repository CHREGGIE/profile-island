import sys, segno
from PIL import Image, ImageDraw, ImageFont
out=sys.argv[1]
W,H=1290,2796                      # iPhone Pro Max lock screen; scales down cleanly on others
img=Image.new("RGB",(W,H),"#0b0d10")
d=ImageDraw.Draw(img)
q=segno.make("https://profileisland.com/c/card",error="q",micro=False)
m=[list(r) for r in q.matrix]; n=len(m)
panel=880; pad=4; u=panel//(n+2*pad); size=u*(n+2*pad)
x0=(W-size)//2; y0=1180                # below the clock and widgets
d.rounded_rectangle([x0-24,y0-24,x0+size+24,y0+size+24+190],radius=48,fill="#ffffff")
for y,row in enumerate(m):
    for x,v in enumerate(row):
        if v: d.rectangle([x0+(x+pad)*u,y0+(y+pad)*u,x0+(x+pad+1)*u-1,y0+(y+pad+1)*u-1],fill="#000000")
f1=ImageFont.truetype("/usr/share/fonts/opentype/inter/Inter-SemiBold.otf",64)
f2=ImageFont.truetype("/usr/share/fonts/opentype/inter/Inter-Medium.otf",44)
cx=W//2; ty=y0+size+40
d.text((cx,ty),"Greg Grinman",font=f1,fill="#0b0d10",anchor="mt")
d.text((cx,ty+86),"profileisland.com/c/card",font=f2,fill="#3a4450",anchor="mt")
img.save(out,optimize=True)
print(img.size, "module px", u)
