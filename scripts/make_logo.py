#!/usr/bin/env python3
"""Generate the Hand-Crafted by Nana logo family (all text converted to outlines).
Fonts: Yellowtail (script) and Zilla Slab SemiBold (small caps), both SIL OFL.
Outputs SVG + PNG into /workspace/nana-logo. One-colour artwork: works as a burn/stamp mark."""
import math, subprocess, sys
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen

G="/usr/share/fonts/truetype/sand-box/google/"
SCRIPT=TTFont(G+"Yellowtail/Yellowtail-Regular.ttf")
SLAB=TTFont(G+"Zilla Slab/ZillaSlab-SemiBold.ttf")

def glyph_path(font, ch, size, x=0, y=0, rot=0, flipy=True):
    """Return (svg path d, advance) for char placed with origin at (x,y) baseline, rotated rot degrees (cw)."""
    gs=font.getGlyphSet(); cmap=font.getBestCmap(); name=cmap[ord(ch)]
    upm=font['head'].unitsPerEm; s=size/upm
    adv=gs[name].width*s
    return name,s,adv

def outline(font, name, s, tx, ty, rot=0, ox=0):
    """path d for glyph scaled s, shifted by ox horizontally (glyph space px) then rotated and translated."""
    gs=font.getGlyphSet(); pen=SVGPathPen(gs, ntos=lambda v: f"{v:.2f}")
    r=math.radians(rot); c,sn=math.cos(r),math.sin(r)
    # glyph pt (gx,gy) font units -> local (gx*s+ox, -gy*s) -> rotate -> translate
    a=s*c; b=s*sn; cc=-(-s)*sn*-1  # placeholder, recomputed below
    # matrix: x' = c*(gx*s+ox) - sn*(-gy*s) + tx ; y' = sn*(gx*s+ox) + c*(-gy*s) + ty
    m=(c*s, sn*s, sn*s, -c*s, c*ox+tx, sn*ox+ty)
    # fontTools affine (xx, xy, yx, yy, dx, dy): x'=xx*x+yx*y+dx ; y'=xy*x+yy*y+dy
    xx=c*s; xy=sn*s; yx=sn*s; yy=-c*s
    # check: x' = c*s*gx - sn*(-s*gy) = c*s*gx + sn*s*gy  -> yx = sn*s ✓ ; y' = sn*s*gx + c*(-s*gy) -> yy=-c*s ✓
    tp=TransformPen(pen,(xx,xy,yx,yy,c*ox+tx,sn*ox+ty))
    gs[name].draw(tp)
    return pen.getCommands()

def text_width(font, text, size, track=0):
    gs=font.getGlyphSet(); cmap=font.getBestCmap(); upm=font['head'].unitsPerEm
    return sum(gs[cmap[ord(ch)]].width*size/upm for ch in text)+track*(len(text)-1)

def flat_text(font,text,size,cx,base,track=0,anchor="middle"):
    cmap=font.getBestCmap(); gs=font.getGlyphSet(); upm=font['head'].unitsPerEm; s=size/upm
    w=text_width(font,text,size,track); x=cx-w/2 if anchor=="middle" else cx
    ds=[]
    for ch in text:
        n=cmap[ord(ch)]
        ds.append(outline(font,n,s,x,base)); x+=gs[n].width*s+track
    return " ".join(ds), w

def arc_text(font,text,size,cx,cy,R,track,bottom=False):
    cmap=font.getBestCmap(); gs=font.getGlyphSet(); upm=font['head'].unitsPerEm; s=size/upm
    advs=[gs[cmap[ord(ch)]].width*s for ch in text]
    total=sum(advs)+track*(len(text)-1)
    ds=[]; pos=-total/2
    for ch,adv in zip(text,advs):
        mid=pos+adv/2  # arc length along baseline
        a=mid/R  # radians
        if not bottom:
            px=cx+R*math.sin(a); py=cy-R*math.cos(a); rot=math.degrees(a)
        else:
            px=cx+R*math.sin(a); py=cy+R*math.cos(a); rot=-math.degrees(a)
        ds.append(outline(font,cmap[ord(ch)],s,px,py,rot,ox=-adv/2))
        pos+=adv+track
    return " ".join(ds)

HEART="M0,-26 C-8,-44 -40,-44 -40,-18 C-40,6 -14,24 0,40 C14,24 40,6 40,-18 C40,-44 8,-44 0,-26 Z"
def heart_rings(cx,cy,scale,sw,color,rings=3):
    out=[]
    for i in range(rings):
        k=scale*(1-i*0.27)
        # constant visual stroke width: divide by k
        out.append(f'<path d="{HEART}" transform="translate({cx} {cy}) scale({k:.3f})" fill="none" stroke="{color}" stroke-width="{sw/k:.2f}" stroke-linejoin="round"/>')
    # tiny centre seed
    out.append(f'<circle cx="{cx}" cy="{cy-2*scale:.1f}" r="{2.4*scale:.1f}" fill="{color}"/>')
    return "\n".join(out)

def emblem_body(color, cx=300, cy=300):
    nana,w=flat_text(SCRIPT,"Nana",200,cx,cy+58,track=0)
    top=arc_text(SLAB,"HAND-CRAFTED BY",44,cx,cy,212,9)
    bot=arc_text(SLAB,"CUSTOM HOME DECOR",36,cx,cy,252,7,bottom=True)
    return f'''<circle cx="{cx}" cy="{cy}" r="284" fill="none" stroke="{color}" stroke-width="12"/>
<circle cx="{cx}" cy="{cy}" r="262" fill="none" stroke="{color}" stroke-width="3.5"/>
<path d="{top}" fill="{color}"/>
<path d="{bot}" fill="{color}"/>
<path d="{nana}" fill="{color}"/>
{heart_rings(cx,cy+112,0.78,3.2,color)}
<circle cx="{cx-228}" cy="{cy+15}" r="5" fill="{color}"/><circle cx="{cx+228}" cy="{cy+15}" r="5" fill="{color}"/>'''

def svg(w,h,body,bg=None,title="Hand-Crafted by Nana"):
    b=f'<rect width="{w}" height="{h}" fill="{bg}"/>' if bg else ""
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img" aria-label="{title}"><title>{title}</title>\n{b}\n{body}\n</svg>\n'

def wordmark_body(color):
    # 900x420 stacked lockup: small caps line, big script, heart + rules
    cx=450
    small,_=flat_text(SLAB,"HAND-CRAFTED BY",46,cx,58,track=14)
    nana,w=flat_text(SCRIPT,"Nana",310,cx,325)
    return f'''<path d="{small}" fill="{color}"/>
<path d="{nana}" fill="{color}"/>
<rect x="{cx-330}" y="365" width="270" height="4" fill="{color}"/><rect x="{cx+60}" y="365" width="270" height="4" fill="{color}"/>
{heart_rings(cx,367,0.72,3.4,color)}'''

def icon_body(fg,bg):
    # 512 square: rounded plate, ring, Nana, heart
    nana,w=flat_text(SCRIPT,"Nana",190,256,290)
    return f'''<rect width="512" height="512" rx="104" fill="{bg}"/>
<circle cx="256" cy="256" r="218" fill="none" stroke="{fg}" stroke-width="13"/>
<circle cx="256" cy="256" r="196" fill="none" stroke="{fg}" stroke-width="4"/>
<path d="{nana}" fill="{fg}"/>
{heart_rings(256,368,0.86,3.6,fg)}'''

def lockup_body(color):
    # compact header lockup, 460x150: small caps over script
    sw=text_width(SLAB,"HAND-CRAFTED BY",27,9); nw=text_width(SCRIPT,"Nana",132)
    W=max(sw,nw)+20
    small,_=flat_text(SLAB,"HAND-CRAFTED BY",27,W/2,30,track=9)
    nana,_=flat_text(SCRIPT,"Nana",132,W/2,128)
    return W,f'<path d="{small}" fill="{color}"/><path d="{nana}" fill="{color}"/>'

DARK="#3B2416"; LIGHT="#F6EEDF"; CREAM="#F7F0E4"
OUT="/workspace/nana-logo/"
def w(name,s): open(OUT+name,"w").write(s)
# SVGs
w("nana-emblem-dark.svg",svg(600,600,emblem_body(DARK)))
w("nana-emblem-light.svg",svg(600,600,emblem_body(LIGHT)))
w("nana-emblem-burn-black.svg",svg(600,600,emblem_body("#000000")))
w("nana-wordmark-dark.svg",svg(900,420,wordmark_body(DARK)))
w("nana-wordmark-light.svg",svg(900,420,wordmark_body(LIGHT)))
w("nana-wordmark-burn-black.svg",svg(900,420,wordmark_body("#000000")))
w("nana-icon.svg",svg(512,512,icon_body(LIGHT,DARK)))
w("nana-icon-light.svg",svg(512,512,icon_body(DARK,LIGHT)))
for nm,col in (("dark",DARK),("light",LIGHT)):
    W,b=lockup_body(col); w(f"nana-lockup-{nm}.svg",svg(int(W),150,b))
# previews for PNG rendering
for n,bg in [("nana-emblem-dark",None),("nana-emblem-light",None),("nana-wordmark-dark",None),("nana-wordmark-light",None),("nana-emblem-burn-black",None),("nana-wordmark-burn-black",None),("nana-icon",None),("nana-icon-light",None)]:
    pass
print("svgs written")
