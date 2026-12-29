from fontTools.t1Lib import T1Font
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.basePen import BasePen
from fontTools.pens.boundsPen import BoundsPen
from PIL import Image, ImageDraw
PLUM=(0x2b,0x65,0xa0); WHITE=(255,255,255)
f=T1Font('/usr/share/fonts/X11/Type1/c0632bt_.pfb'); gs=f.getGlyphSet()
g=gs['A']
bp=BoundsPen(gs); g.draw(bp); x0,y0,x1,y1=bp.bounds
# SVG: 100x100 viewBox, rounded square, glyph centred, height 58
H=58; s=H/(y1-y0); w=(x1-x0)*s
tx=(100-w)/2 - x0*s; ty=(100+H)/2 + y0*s  # flip y
sp=SVGPathPen(gs); g.draw(sp); d=sp.getCommands()
svg=f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100"><rect width="100" height="100" rx="18" fill="#2b65a0"/><path fill="#fff" transform="translate({tx:.2f} {ty:.2f}) scale({s:.5f} {-s:.5f})" d="{d}"/></svg>'''
open('favicon.svg','w').write(svg)
class Poly(BasePen):
    def __init__(s,gs): super().__init__(gs); s.polys=[]; s.cur=[]
    def _moveTo(s,p): s.cur=[p]
    def _lineTo(s,p): s.cur.append(p)
    def _curveToOne(s,p1,p2,p3):
        p0=s.cur[-1]
        for i in range(1,17):
            t=i/16; a=(1-t)**3; b=3*(1-t)**2*t; c=3*(1-t)*t*t; e=t**3
            s.cur.append((a*p0[0]+b*p1[0]+c*p2[0]+e*p3[0],a*p0[1]+b*p1[1]+c*p2[1]+e*p3[1]))
    def _closePath(s): s.polys.append(s.cur); s.cur=[]
    _endPath=_closePath
pp=Poly(gs); g.draw(pp)
def render(size,rounded=True,pad_rx=0.18):
    S=size*4; im=Image.new('RGBA',(S,S),(0,0,0,0)); dr=ImageDraw.Draw(im)
    if rounded: dr.rounded_rectangle([0,0,S-1,S-1],radius=int(S*pad_rx),fill=PLUM)
    else: dr.rectangle([0,0,S-1,S-1],fill=PLUM)
    k=S/100
    # even-odd fill: draw outer contours white, then counters accent via XOR mask
    mask=Image.new('1',(S,S),0)
    for poly in pp.polys:
        pts=[((tx+x*s)*k,(ty-y*s)*k) for x,y in poly]
        m=Image.new('1',(S,S),0); ImageDraw.Draw(m).polygon(pts,fill=1)
        from PIL import ImageChops
        mask=ImageChops.logical_xor(mask,m)
    im.paste(Image.new('RGBA',(S,S),WHITE+(255,)),(0,0),mask.convert('L'))
    return im.resize((size,size),Image.LANCZOS)
render(180,rounded=False).save('apple-touch-icon.png')
render(512,rounded=False).save('substack-logo-512.png')
render(64).save('favicon-64.png')
render(256).save('preview-256.png')
print('done', len(d))
