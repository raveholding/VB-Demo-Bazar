"""Genera los logos de Bazar Salta (logo_menu.png cuadrado ciruela y logo_ticket.png en negro sobre blanco para la térmica)."""
import os
from PIL import Image,ImageDraw,ImageFont
here=os.path.dirname(os.path.abspath(__file__))
SER='/usr/share/fonts/truetype/google-fonts/ofl/gelasio/Gelasio[wght].ttf'
SAN='/usr/share/fonts/truetype/google-fonts/ofl/dmsans/DMSans[opsz,wght].ttf'
def font(p,n,w=None):
    f=ImageFont.truetype(p,n)
    try:
        if w: f.set_variation_by_axes([w] if 'gelasio' in p.lower() else [14,w])
    except Exception: pass
    return f
N=400;im=Image.new('RGBA',(N,N),(0,0,0,0));d=ImageDraw.Draw(im)
d.rounded_rectangle((0,0,N-1,N-1),radius=86,fill='#2B1230')
d.ellipse((306,42,354,90),fill='#F6B93B')                      # sol (temporada)
f=font(SER,214,700);t='BS';bb=d.textbbox((0,0),t,font=f)
d.text(((N-(bb[2]-bb[0]))/2-bb[0],(N-(bb[3]-bb[1]))/2-bb[1]+18),t,font=f,fill='#FFF8F3')
d.rounded_rectangle((96,318,304,330),radius=6,fill='#D81B60')   # línea frambuesa
im.save(os.path.join(here,'logo_menu.png'),optimize=True)
T=Image.new('RGB',(432,214),'white');d=ImageDraw.Draw(T)
f1=font(SER,50,700);f2=font(SAN,22,500)
for txt,fn,y in [('BAZAR SALTA',f1,58),('bazar · cocina · electro · temporada',f2,140)]:
    bb=d.textbbox((0,0),txt,font=fn);d.text(((432-(bb[2]-bb[0]))/2-bb[0],y),txt,font=fn,fill='black')
T.save(os.path.join(here,'logo_ticket.png'),optimize=True)
print('logos ok')
