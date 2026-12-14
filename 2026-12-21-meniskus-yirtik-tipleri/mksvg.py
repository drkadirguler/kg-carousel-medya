import base64, json, sys
sys.path.insert(0,'.')
from math import cos, sin, radians
exec(open('tears.py').read().split("def draw(")[0])  # geometry helpers (P, CX..)
D='/home/claude/kg-carousel-medya/2026-12-21-meniskus-yirtik-tipleri/'
def uri(f): return 'data:image/png;base64,'+base64.b64encode(open(D+f,'rb').read()).decode()
SANS="Carlito,'DejaVu Sans',sans-serif"; SERIF="'Liberation Serif',serif"
W,H=940,600
def tile(x,y,img,name,lines):
    h=262; w=round(630*h/700)
    s=f'<image href="{uri(img)}" x="{x+8}" y="{y+19}" width="{w}" height="{h}"/>'
    s+=f'<text x="{x+w+22}" y="{y+95}" font-family="{SERIF}" font-weight="700" font-size="30" fill="{{ACC}}">{name}</text>'
    for k,l in enumerate(lines):
        s+=f'<text x="{x+w+22}" y="{y+137+k*30}" font-family="{SANS}" font-size="25" fill="{{FG}}">{l}</text>'
    return s
def grid(items,fn):
    s=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}">'
    s+=f'<line x1="470" y1="25" x2="470" y2="575" stroke="{{LINE}}" stroke-width="2"/><line x1="25" y1="300" x2="915" y2="300" stroke="{{LINE}}" stroke-width="2"/>'
    for k,(img,name,lines) in enumerate(items):
        s+=tile((k%2)*470,(k//2)*300,img,name,lines)
    open(D+fn,'w').write(s+'</svg>')
grid([('tear_uzunlamasina_t.png','Uzunlamasına',['Liflere paralel.','Onarılabilir','olabilir.']),
      ('tear_radyal_t.png','Radyal',['İç kenardan dışa','doğru; lifleri','keser.']),
      ('tear_yatay_t.png','Yatay',['Menisküsü alt ve','üst kat olarak','ayırır. İleri yaşta sık.']),
      ('tear_flep_t.png','Flep',['Sarkan, dengesiz','bir parça.'])],'grid1.svg')
grid([('tear_kova_t.png','Kova sapı',['Parça yerinden','oynar, dizi','kilitleyebilir.']),
      ('tear_kok_t.png','Kök yırtığı',['Menisküsün','kemiğe tutunduğu','yerde.']),
      ('tear_rampa_t.png','Rampa',['Arka kenarda;','sıklıkla ön çapraz','bağ yırtığıyla.']),
      ('tear_kompleks_t.png','Kompleks',['Birden fazla','yırtık çizgisi.'])],'grid2.svg')
# zones
sc=560/700; ox,oy=380,20
def Q(a,f):
    x,y=P(a,f); return (ox+(x-70)*sc, oy+(y-90)*sc)
s=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}"><image href="{uri("menisk_temiz_t.png")}" x="{ox}" y="{oy}" width="{630*sc:.0f}" height="560"/>'
for f in (0.72,0.42):
    pts=' '.join(f'{Q(a,f)[0]:.1f},{Q(a,f)[1]:.1f}' for a in range(105,256,3))
    s+=f'<polyline points="{pts}" fill="none" stroke="#fff" stroke-width="2.5" stroke-dasharray="7 7" opacity=".85"/>'
labs=[(205,0.86,'Kırmızı bölge','Dış %10–25 · kan var','İyileşme şansı en yüksek',70),
      (180,0.57,'Kırmızı-beyaz','Geçiş bölgesi','İyileşme değişken',245),
      (157,0.2,'Beyaz bölge','Neredeyse kansız','Kendiliğinden iyileşmez',420)]
for a,f,t1,t2,t3,ty in labs:
    px,py=Q(a,f)
    s+=f'<circle cx="{px:.1f}" cy="{py:.1f}" r="7" fill="#fff"/><polyline points="{px:.1f},{py:.1f} 360,{ty+10} 300,{ty+10}" fill="none" stroke="#fff" stroke-width="2"/>'
    s+=f'<text x="20" y="{ty}" font-family="{SERIF}" font-weight="700" font-size="33" fill="{{ACC}}">{t1}</text>'
    s+=f'<text x="20" y="{ty+38}" font-family="{SANS}" font-size="25" fill="{{FG}}">{t2}</text>'
    s+=f'<text x="20" y="{ty+70}" font-family="{SANS}" font-size="25" fill="{{SUB}}">{t3}</text>'
open(D+'zonlar.svg','w').write(s+'</svg>')
# cover
s=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}"><image href="{uri("tear_uzunlamasina_t.png")}" x="{(W-540)/2:.0f}" y="0" width="540" height="600"/></svg>'
open(D+'kapak.svg','w').write(s)
