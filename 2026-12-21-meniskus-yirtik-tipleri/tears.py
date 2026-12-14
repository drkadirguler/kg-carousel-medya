import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from math import cos, sin, radians
base=Image.open('ust.png').convert('RGB')
CX,CY=470,440
A=np.array([-180,-160,-140,-120,-100,-80,-60,40,60,80,100,120,140,160,180])
RI=np.array([192,194,202,213,220,212,193,218,189,209,213,206,196,191,192])
RO=np.array([366,367,364,353,335,302,270,252,246,299,327,345,357,363,366])
def norm(a):
    a=((a+180)%360)-180
    return a
def rin(a):  return float(np.interp(norm(a),A,RI))
def rout(a): return float(np.interp(norm(a),A,RO))
def P(a,f):  # f: 0 inner edge .. 1 outer edge
    r=rin(a)+f*(rout(a)-rin(a)); t=radians(a); return (CX+r*cos(t), CY+r*sin(t))
def arc(a0,a1,f,n=60): return [P(a0+(a1-a0)*k/n,f) for k in range(n+1)]
def line(a0,f0,a1,f1,n=20): return [P(a0+(a1-a0)*k/n, f0+(f1-f0)*k/n) for k in range(n+1)]
T={
 'uzunlamasina':[arc(150,215,0.5)],
 'radyal':[line(180,-0.03,180,0.62)],
 'yatay':[arc(140,220,0.08)],
 'flep':[line(160,-0.03,178,0.5)+arc(178,205,0.5)],
 'papagan':[line(175,-0.03,190,0.55),line(205,-0.03,190,0.55)],
 'kompleks':[arc(150,215,0.45),line(165,-0.03,165,0.45),line(200,0.45,190,0.85)],
 'kova':[arc(105,255,0.45)],
 'kok':[line(57,-0.1,57,1.1)],
 'rampa':[arc(68,108,0.93)],
}

arr=np.asarray(base).astype(float)
r_,g_,b_=arr[...,0],arr[...,1],arr[...,2]
al=np.maximum(np.clip((r_-b_+25)/35.0,0,1),np.clip((np.minimum(r_,g_)-130)/40,0,1))
ALPHA=Image.fromarray((al*255).astype('uint8')).filter(ImageFilter.GaussianBlur(1.2))
BASE_T=base.convert('RGBA'); BASE_T.putalpha(ALPHA)
def draw(name,dashed=False):
    im=BASE_T.copy()
    glow=Image.new('RGBA',im.size,(0,0,0,0)); g=ImageDraw.Draw(glow)
    lay=Image.new('RGBA',im.size,(0,0,0,0)); d=ImageDraw.Draw(lay)
    for pts in T[name]:
        g.line(pts,fill=(255,60,40,170),width=34,joint='curve')
        if name=='yatay':
            for k in range(0,len(pts)-1,4): d.line(pts[k:k+3],fill=(210,20,20,255),width=13)
        else:
            d.line(pts,fill=(190,15,20,255),width=15,joint='curve')
            d.line(pts,fill=(255,110,90,255),width=5,joint='curve')
    glow=glow.filter(ImageFilter.GaussianBlur(12))
    # glow only on meniscus
    ga=np.minimum(np.asarray(glow)[...,3],np.asarray(ALPHA)); glow.putalpha(Image.fromarray(ga.astype('uint8')))
    im=Image.alpha_composite(im,glow); im=Image.alpha_composite(im,lay)
    if name=='kova':
        a=ImageDraw.Draw(im); p0=P(180,0.25); p1=(p0[0]+85,p0[1])
        a.line([p0,p1],fill=(255,255,255,240),width=7)
        a.polygon([(p1[0]+22,p1[1]),(p1[0]-4,p1[1]-17),(p1[0]-4,p1[1]+17)],fill=(255,255,255,240))
    im.crop((70,90,700,790)).save(f'tear_{name}_t.png')
for n in T: draw(n)
c=BASE_T.crop((70,90,700,790)); c.save('menisk_temiz_t.png')
