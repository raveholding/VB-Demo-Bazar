#!/usr/bin/env python3
"""Convierte la demo armada de Accesorios para Ellos (Sistema VB V27 + tienda) en «Bazar Salta»:
bazar, cocina, electro de cocina y artículos de temporada (verano y Navidad). Catálogo, promociones, textos,
datos de ejemplo, colores (ciruela / frambuesa / sol sobre crema) y logos.
Uso: python3 fuentes/patch_bazar.py <index.html>"""
import re,sys,os,base64
here=os.path.dirname(os.path.abspath(__file__))
path=sys.argv[1]
s=open(path,encoding='utf-8').read()
def rep(a,b,n=1):
    global s
    c=s.count(a); assert c>=1,('no encontrado',a[:90])
    if n and c!=n: print('AVISO',c,'ocurrencias (esperaba',n,')',a[:60])
    s=s.replace(a,b)
def block(a,end,new):
    global s
    i=s.index(a);j=s.index(end,i)+len(end);s=s[:i]+new+s[j:]
# ---- 1) categorías y catálogo ----
C=[('nl-coc','Cocina','#2b1230','Cocina'),('nl-mes','Mesa y vajilla','#4a1f52','Mesa'),('nl-mat','Mate y café','#6b2d5c','Mate y café'),
   ('nl-ele','Electro de cocina','#8a3b6a','Electro'),('nl-tem','Verano y temporada','#a8527a','Verano'),('nl-nav','Navidad','#c26a8a','Navidad')]
block('function nlCats(){return[',"alcohol:false}];}","function nlCats(){return["+",\n ".join("{id:'%s',name:'%s',color:'%s',mNom:'%s',mTitle:'%s',layout:'grid',alcohol:false}"%(a,b,c,d,b) for a,b,c,d in C)+"];}")
FAM=[('coc-sar','Sartén antiadherente 24 cm','nl-coc',24900,.45,['rojo','negro'],1),
 ('coc-oll','Olla de acero con tapa 20 cm','nl-coc',32900,.46,['plata','rojo'],1),
 ('coc-ute','Set de utensilios de silicona x3','nl-coc',14900,.40,['negro','rojo','verde'],1),
 ('coc-tab','Tabla de picar de madera','nl-coc',9900,.38,['madera'],1),
 ('mes-vas','Set de 6 vasos de vidrio','nl-mes',12900,.40,['blanco','azul'],1),
 ('mes-taz','Taza de cerámica 350 ml','nl-mes',4900,.36,['blanco','rosa','azul'],1),
 ('mes-cub','Set de cubiertos 24 piezas','nl-mes',29900,.44,['plata','dorado'],1),
 ('mat-ter','Termo de acero 1 L','nl-mat',39900,.48,['negro','verde','rojo'],1),
 ('mat-mat','Mate de calabaza forrado','nl-mat',11900,.40,['negro','marron'],1),
 ('mat-caf','Cafetera italiana 6 tazas','nl-mat',21900,.44,['plata','rojo'],1),
 ('ele-lic','Licuadora 1,5 L 600 W','nl-ele',64900,.55,['negro','blanco'],0),
 ('ele-pav','Pava eléctrica 1,7 L','nl-ele',42900,.54,['plata','negro'],0),
 ('ele-tos','Tostadora 2 rebanadas','nl-ele',36900,.54,['plata','rojo'],0),
 ('ele-fre','Freidora de aire 4 L','nl-ele',119900,.58,['negro'],0),
 ('ele-bat','Batidora de mano','nl-ele',45900,.55,['blanco','rojo'],0),
 ('tem-ven','Ventilador de pie 16"','nl-tem',79900,.56,['blanco','negro'],0),
 ('tem-con','Conservadora 24 L','nl-tem',54900,.50,['azul','rojo'],1),
 ('tem-jar','Jarra con tapa 2 L','nl-tem',8900,.38,['verde','azul'],1),
 ('nav-arb','Árbol de Navidad 1,50 m','nl-nav',89900,.50,['verde','blanco'],0),
 ('nav-luc','Luces LED x100','nl-nav',12900,.40,['calida','fria'],1),
 ('nav-bol','Set de 12 bolas navideñas','nl-nav',9900,.38,['rojo','dorado','plata'],1)]
block('function nlFams(){return[',']];}',"function nlFams(){return[\n"+",\n".join(" ['%s','%s','%s',%d,%.2f,'u',[],0,0,0,[%s],%d,'u']"%(a,b.replace("'","\\'"),c,d,e,",".join("'%s'"%x for x in f),g) for a,b,c,d,e,f,g in FAM)+"];}")
rep("marron:['Marrón','#6b4a2f']}","marron:['Marrón','#6b4a2f'],madera:['Madera','#b9895a'],calida:['Luz cálida','#f6c768'],fria:['Luz fría','#cfe8ff']}")
block('function nlTikTok(){return[','];}',"""function nlTikTok(){return[
 {code:'BZ-101',title:'Papas en la freidora de aire en 15 minutos',fam:'ele-fre',views:742000},
 {code:'BZ-102',title:'El termo que mantiene el agua caliente todo el día',fam:'mat-ter',views:518000},
 {code:'BZ-103',title:'Armá tu árbol de Navidad en 5 minutos',fam:'nav-arb',views:903000},
 {code:'BZ-104',title:'Sartén antiadherente: el huevo que no se pega',fam:'coc-sar',views:366000},
 {code:'BZ-105',title:'Mesa navideña con vasos y bolas a juego',fam:'mes-vas',views:281000},
 {code:'BZ-106',title:'Ventilador de pie: silencioso para dormir',fam:'tem-ven',views:455000},
 {code:'BZ-107',title:'Café de cafetera italiana como en el bar',fam:'mat-caf',views:197000},
 {code:'BZ-108',title:'Luces LED: cálidas o frías, ¿cuál va con tu casa?',fam:'nav-luc',views:624000}];}""")
# ---- 2) promociones del rubro ----
rep("{id:'pr-2x1',name:'2x1 en gorras',type:'2x1',fam:['gor-bei','gor-tru'],on:true,note:'Llevás 2 gorras de estos modelos y la de menor precio va sin cargo (ejemplo).'}",
    "{id:'pr-2x1',name:'2x1 en tazas',type:'2x1',fam:['mes-taz'],on:true,note:'Llevás 2 tazas y la de menor precio va sin cargo (ejemplo).'}")
rep("cats:['nl-gor','nl-rel','nl-ani','nl-len','nl-acc'],on:true,note:'Desde 3 productos de estas categorías, 15 % de descuento (ejemplo).'}",
    "cats:['nl-coc','nl-mes','nl-mat','nl-nav'],on:true,note:'Desde 3 productos de bazar, mate o Navidad, 15 % de descuento (ejemplo).'}")
rep("{id:'pr-combo',name:'Combo reloj + accesorio −10 %',type:'combo',catsA:['nl-rel'],catsB:['nl-gor','nl-ani','nl-len','nl-acc'],pct:10,on:true,note:'Llevando un reloj y una gorra, joya, lentes o accesorio, 10 % de descuento sobre los dos (ejemplo).'}",
    "{id:'pr-combo',name:'Combo electro + cocina −10 %',type:'combo',catsA:['nl-ele'],catsB:['nl-coc','nl-mes','nl-mat'],pct:10,on:true,note:'Llevando un electro de cocina y un artículo de cocina, mesa o mate, 10 % de descuento sobre los dos (ejemplo).'}")
rep("why='combo reloj + accesorio';","why='combo electro + cocina';")
s=s.replace('**2x1 en gorras**','**2x1 en tazas**').replace('**2x1 on caps**','**2x1 on mugs**')
# ---- 3) datos de ejemplo: ventas, pedidos online, proveedores, mensajes ----
block("const famW={","};","const famW={'mat-ter':6,'coc-sar':5,'ele-fre':5,'nav-arb':4,'nav-luc':5,'nav-bol':4,'mes-vas':4,'mes-taz':5,'tem-ven':3,'tem-con':3,'tem-jar':3,'coc-oll':3,'coc-ute':3,'coc-tab':2,'mes-cub':2,'mat-mat':4,'mat-caf':2,'ele-lic':2,'ele-pav':3,'ele-tos':2,'ele-bat':2};")
for a,b in [("[[find('rel-bri','dorado','U'),1],[find('col-dij','dorado','U'),1]]","[[find('ele-fre','negro','U'),1],[find('mat-ter','verde','U'),1]]"),
 ("[[find('gor-pla','negro','U'),2]]","[[find('nav-luc','calida','U'),2]]"),
 ("[[find('rel-cro','plata','U'),1],[find('pul-ace','plata','U'),1]]","[[find('tem-ven','blanco','U'),1],[find('tem-jar','verde','U'),1]]"),
 ("[[find('gor-bei','azul','U'),1],[find('len-avi','negro','U'),1]]","[[find('coc-sar','rojo','U'),1],[find('coc-ute','rojo','U'),1]]"),
 ("[[find('col-cad','plata','U'),1]]","[[find('nav-arb','verde','U'),1]]"),
 ("[[find('rel-cla','dorado','U'),1]]","[[find('mes-cub','plata','U'),1]]")]:
    rep(a,b)
rep("const rel=S.products.filter(p=>p.fam==='rel-bri'||p.fam==='rel-cro').slice(0,4);","const rel=S.products.filter(p=>p.fam==='coc-sar'||p.fam==='coc-oll').slice(0,4);")
rep("observaciones:'Compra de relojes (ejemplo)'","observaciones:'Compra de ollas y sartenes (ejemplo)'")
rep("const bij=S.products.filter(p=>p.fam==='col-dij'||p.fam==='pul-ace').slice(0,4);","const bij=S.products.filter(p=>p.fam==='ele-fre'||p.fam==='ele-pav').slice(0,4);")
rep("observaciones:'Compra de cadenas y pulseras (ejemplo) · a cuenta corriente'","observaciones:'Compra de electro de cocina (ejemplo) · a cuenta corriente'")
rep("'Distribuidora de Relojes Norte S.A. (ejemplo)'","'Distribuidora Bazar del Norte S.A. (ejemplo)'")
rep("'Bijouterie Mayorista del Norte (ejemplo)'","'Electro Mayorista Salta (ejemplo)'")
for a,b in [('¡Hola! ¿El reloj con brillos dorado lo tienen en el local?','¡Hola! ¿La freidora de aire de 4 L la tienen en el local?'),
 ('¿Tienen guía de talles para los anillos?','¿Hacen envíos de la conservadora al interior?'),
 ('Entraron relojes y gorras nuevas. ¿Te mando la lista?','Entraron termos y artículos de Navidad. ¿Te mando la lista?'),
 ("'Bijou Norte, revendedora (ejemplo)'","'Bazar Norte, revendedora (ejemplo)'"),
 ('Ordenar vitrinas y reponer exhibidores','Ordenar góndolas y reponer exhibidores'),
 ("reward:'Un accesorio de regalo (hasta $ 12.000) — ejemplo'","reward:'Un set de vasos de regalo (hasta $ 12.000) — ejemplo'")]:
    if a in s: s=s.replace(a,b)
    else: print('AVISO no encontrado',a[:50])
# ---- 4) tienda: textos, más vendidos, banners y fichas ----
rep("var AP_DESC={","var AP_DESC0={")
rep("var AP_ACC=['nl-gor','nl-rel','nl-ani','nl-len','nl-acc'];",
    "var AP_DESC={'nl-coc':'Para cocinar todos los días: resistente, fácil de limpiar y pensado para durar.','nl-mes':'Para poner una mesa linda todos los días y en las fiestas.','nl-mat':'Para el mate y el café de todos los días, en casa o de viaje.','nl-ele':'Electro de cocina con garantía oficial del fabricante (ejemplo). Consultá voltaje y repuestos por WhatsApp.','nl-tem':'Para pasar el verano fresco, en casa o al aire libre.','nl-nav':'Decoración navideña para armar tu árbol y tu mesa de fiestas.'};\\nvar AP_ACC=[];")
rep("'Producto de temporada, elegido para combinar con todo. Mirá la guía de medidas para elegir tu talle.'","'Producto de bazar elegido para tu casa. Consultá stock y envío por WhatsApp.'")
rep("var AP_BEST=['rel-bri','gor-bei','col-dij','rel-cro','gor-pla','len-avi'];","var AP_BEST=['mat-ter','coc-sar','ele-fre','nav-arb','tem-ven','mes-vas'];")
rep("t:'Relojes, gorras, cadenas y más',s:'Lo que viste en TikTok, a un toque.',b:'Comprar ahora',a:'best',art:['gor-bei','#E8DFCC','rel-cla','#C9A24A']","t:'Bazar, cocina y temporada',s:'Lo que viste en TikTok, a un toque.',b:'Comprar ahora',a:'best',art:['ele-fre','#F3E4DB','mat-ter','#F6B93B']")
rep("art:['ani-sel','#C9A24A','col-cad','#C4C6CC']","art:['nav-bol','#F6B93B','mes-taz','#F3E4DB']")
rep("art:['abr-hbo','#D8CDB5','len-avi','#C9A24A']","art:['tem-con','#F3E4DB','coc-oll','#F6B93B']")
rep("Estilo para todos los días","Bazar · cocina · temporada")
rep("talle o stock por WhatsApp","stock por WhatsApp")
s=s.replace("['swap','Cambios por talle']","['swap','Cambios y garantía']").replace('Cambios por talle según la política del local','Cambios y garantía según la política del local')
# ---- 5) marca, contacto y datos del local (de ejemplo) ----
TX=[('<title>Accesorios para Ellos · Moda Salta Capital — Demo</title>','<title>Bazar Salta · Bazar, cocina, electro y temporada — Demo Sistema VB</title>'),
 ('Relojes, gorras y accesorios · Salta · Argentina','Bazar, cocina, electro y temporada · Salta · Argentina'),
 ('Relojes, gorras y accesorios · Salta','Bazar, cocina, electro y temporada · Salta'),
 ('Watches, caps & accessories · Salta','Homeware, kitchen & seasonal · Salta'),('Fashion store · Salta','Homeware store · Salta'),
 ('Caseros 1036, Salta, Argentina','Salta Capital, Argentina'),('Caseros+1036+Salta+Argentina','Salta+Capital+Argentina'),
 ('Caseros 1036, Salta Capital','Salta Capital (dirección de ejemplo)'),('Caseros 1036','Salta Capital (dirección de ejemplo)'),
 ("phone:'(387) 474-7135',wa:'5493874747135',ig:'accesorios_para_ellos'","phone:'(387) 448-4132',wa:'5493874484132',ig:''"),
 ("social:[{k:'instagram',label:'Instagram',handle:'@accesorios_para_ellos',url:'https://www.instagram.com/accesorios_para_ellos/'}]","social:[]"),
 ('Lunes a sábados de 10 a 14 y de 17 a 22','Lunes a sábados de 9 a 13 y de 17 a 21 (ejemplo)'),
 ('vincularbusiness.github.io/accesorios-para-ellos-vb','raveholding.github.io/BazarsaltaDemo'),('accesorios-para-ellos-vb','BazarsaltaDemo'),
 ('svb-accesorios-demo-v4','svb-bazarsalta-demo-v1'),
 ('Vi%20la%20demo%20de%20Accesorios%20para%20Ellos','Vi%20la%20demo%20de%20Bazar%20Salta'),
 ('ACCESORIOS PARA ELLOS','BAZAR SALTA'),('Accesorios para Ellos','Bazar Salta'),('accesorios_para_ellos','bazarsalta')]
parts=re.split(r'(data:[a-z/+-]+;base64,[A-Za-z0-9+/=]+)',s)
for k in range(0,len(parts),2):
    for a,b in TX: parts[k]=parts[k].replace(a,b)
s=''.join(parts)
# ---- 6) colores: ciruela, frambuesa y sol sobre crema (los de la demo anterior de Bazar Salta) ----
HEX=[('#14302C','#2B1230'),('#1F4A42','#4A1F52'),('#25403B','#3D1C44'),('#2F4D47','#4B2A52'),('#0E1A18','#1A0B1D'),('#15262A','#22102A'),('#17211F','#2B1630'),
 ('#44504B','#5A4560'),('#66706B','#7A6682'),('#8A938E','#9B8AA2'),('#B8924A','#E9A92E'),('#8F6F34','#9C1450'),('#8A6D1F','#9C1450'),('#D9BC82','#F8D27A'),('#E9D3A2','#FBE3A8'),
 ('#F6F4EF','#FFF8F3'),('#E8E3D8','#F0DDD3'),('#E6E1D6','#ECD9D0'),('#ECE7DC','#F3E4DB'),('#F0EDE6','#F8EEE7'),('#EFECE4','#F6E9DF'),('#D9D3C5','#E3C9BD'),('#CFC8B9','#DCC2B6'),
 ('#F3F0E8','#FBF1EA'),('#F1EEE6','#FBF1EA'),('#F3EFE6','#FBF1EA'),('#F5F2EB','#FBF1EA'),('#F3F0E9','#FBF1EA'),('#DDD7CA','#E6CFC4'),('rgba\\(20,48,44,','rgba(43,18,48,')]
parts=re.split(r'(data:[a-z/+-]+;base64,[A-Za-z0-9+/=]+)',s)
for k in range(0,len(parts),2):
    for a,b in HEX: parts[k]=re.sub(a+(r'(?![0-9a-fA-F])' if a.startswith('#') else ''),b,parts[k],flags=re.I)
s=''.join(parts)
# botones principales de la tienda en frambuesa (como la demo anterior)
s=s.replace('<style id=\\"fx-css\\">','<style id=\\"fx-css\\">.fx-b1:hover{background:#D81B60!important;color:#fff!important}.fx-k,.fx-fc h4,.fx-fpay span{color:#F6B93B!important}.fx-tag{background:#D81B60!important;color:#fff!important}',1)
# ---- 7) logos ----
def b64(f):return 'data:image/png;base64,'+base64.b64encode(open(os.path.join(here,f),'rb').read()).decode()
m=re.search(r'const LOGO_MENU="(data:[^"]+)"',s);s=s.replace(m.group(1),b64('logo_menu.png'))
m=re.search(r'const LOGO_TICKET="(data:[^"]+)"',s);s=s.replace(m.group(1),b64('logo_ticket.png'))
open(path,'w',encoding='utf-8').write(s)
print('bazar ok',len(s))
