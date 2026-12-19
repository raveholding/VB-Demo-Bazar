# Bazar Salta · Demo Sistema VB (V27)

Demo para **Bazar Salta**: bazar, cocina, electro de cocina y artículos de temporada (verano y Navidad), con venta por WhatsApp, TikTok y tienda online.
Un solo archivo `index.html` (HTML5, app instalable, datos en el navegador). Desarrollado por **Vincular Business** · (387) 4484132 · vincularbusiness@gmail.com

- **Tienda pública:** `#menu` (se abre sola).
- **Panel del equipo:** `#acceso` (también con doble toque sobre el logo de la tienda).

| Usuario | PIN |
|---|---|
| ADMIN | 1234 |
| Supervisor | 1111 |
| Mostrador | 0000 |
| Repartidor | 3333 |

## Qué cambió (2026-11-29)
La demo pasa del sistema liviano de octubre al **Sistema VB completo** (la misma base que Almacén RAVE V27.45 y la demo de Accesorios para Ellos), con el catálogo y los colores de Bazar Salta (ciruela, frambuesa y sol sobre crema):

- **Tienda con frente profesional:** anuncios que rotan (con la cuenta regresiva a Navidad), encabezado con menú de categorías, portada grande, beneficios (envíos, medios de pago, retiro, WhatsApp), «Comprá por categoría», **Los infaltables**, banners de cupón `TIKTOK10` y precio por mayor, **Visto en TikTok** con códigos BZ-101…BZ-108 que se buscan en el buscador, tienda con buscador y filtros, ficha con galería y zoom, carrito con cupón, envío y pago, pedido por WhatsApp, Club de sellos con tarjeta en el celular, favoritos, app instalable y pie completo (Cómo comprar, envíos, medios de pago, botón de arrepentimiento).
- **Catálogo de ejemplo (21 productos, con ilustración propia):** Cocina (sartén, olla, utensilios, tabla), Mesa y vajilla (vasos, tazas, cubiertos), Mate y café (termo, mate, cafetera italiana), Electro de cocina (licuadora, pava eléctrica, tostadora, freidora de aire, batidora), Verano y temporada (ventilador, conservadora, jarra) y Navidad (árbol, luces LED, bolas).
- **Promociones de ejemplo:** 2x1 en tazas · −15 % llevando 3 productos de bazar, mate o Navidad · combo electro + cocina −10 % · por mayor desde $ 150.000 −15 % y desde $ 300.000 −25 % · cupón de bienvenida `TIKTOK10`.
- **Panel ordenado (V27.42):** «Vender POS» (F1) arriba, botones grandes «¿Qué querés hacer?» y 9 secciones sin entradas repetidas: Resumen · Ventas y caja · Pedidos y reparto · Productos y stock · Clientes y Club · Finanzas · Equipo · Menú y web · Sistema. Caja con cortes X/Z, Fiado y cuenta corriente, presupuestos, mermas y devoluciones, proveedores y compras, Club (niveles, cumpleaños, monedero, gift cards, ruleta), atención al cliente con centro de canales, reparto con hoja de ruta, Recursos Humanos, finanzas y contabilidad, redes y canales de venta (TikTok, Instagram/Facebook, WhatsApp, Google Shopping, Marketplaces), auditoría y configuración.

## Checkout online (como Empretienda)
En el carrito, **«Finalizar compra»**: tus datos → entrega (retiro sin cargo, o código postal → cadetería, Andreani o Correo Argentino a domicilio o sucursal, con precio y demora) → pago (**Mercado Pago** con cuotas, **transferencia con −10 %** o **efectivo al retirar**). El pedido entra solo a *Pedidos online y envíos* con el stock reservado y el estado del pago; las transferencias se confirman con un botón. El cliente ve su número de pedido y puede seguirlo desde *Ayuda → Seguí tu pedido*. Se configura en *Menú y web → Tienda online → Checkout y cobros*.
En la demo el pago con Mercado Pago se **simula**; para cobrar de verdad falta la función de servidor del comercio que crea el pago con su Access Token y recibe la confirmación. Prueba: `python3 fuentes/fx_checkout_test.py index.html` → 50/50.

## La demo anterior
La versión de octubre (con temporadas, kits y garantías y service como pantallas propias) sigue disponible sin cambios en [`clasica/`](clasica/index.html). En el sistema nuevo los kits se arman como combos y promociones; **garantías y service no tiene todavía una pantalla propia** (pendiente si el cliente la pide).

## Cómo se arma
`./build.sh` toma la base de Accesorios para Ellos (Sistema VB desde `AlmacenRAVE/fuente` → `build_newlook.py` → `patch_ur.py` + `patch_ape.py`, con el frente `fx_front`) y aplica `fuentes/patch_bazar.py` (catálogo, promociones, textos, colores y logos). Textos de la portada e ilustraciones: `fuentes/fx_cfg_bazar.js`. Logos: `fuentes/mk_logo.py`. App instalable: `fuentes/pwa_bazar.py`.

Pruebas: panel 184/184 (`fuentes/ur_test.py`) y tienda 49/49 (incluye el carrito) (`python3 fuentes/fx_test.py index.html termo`), en Chromium (computadora y celular). No se probó en Safari ni en celulares físicos.

## Pendientes antes de usarla con el cliente real
- Todo es de **ejemplo**: precios, stock, clientes, videos y vistas de TikTok, dirección y horario. El WhatsApp de la demo es el de Vincular Business; se cambia en Configuración.
- Las ilustraciones no son fotos: las fotos y videos reales se cargan en Productos → *Variantes, fotos y video*.
- Pagos, envíos, facturación y redes son simulados en la demo.

## V27.46 · cobros, legales de la web y venta fraccionada (30/11/2026)
- **Vender fraccionado:** en Vender, cada renglón tiene «✂️ Fraccionar»: ¼, ½, ¾, otra fracción, por importe ($) o unidades sueltas del envase (cigarrillos, huevos, caramelos); el precio y el stock se descuentan en proporción.
- **Aviso de transferencias:** cuando una venta o cobro entra por transferencia o QR, el sistema confirma **por voz** y con **notificación** que la plata ya impactó (botón «💸 Cobros» con el historial, voz y notificaciones activables y «Simular transferencia»). En la demo la acreditación es simulada; en el sistema del cliente se conecta con su cuenta de Mercado Pago u otra billetera.
- **Pie de la web:** razón social, CUIT, condición frente al IVA, domicilio y contacto, con el **QR de Data Fiscal (F. 960/D de ARCA)** y el **botón de arrepentimiento** (Res. 424/2020): sin registrarse, entrega un código de identificación al instante y el pedido aparece en «💸 Cobros → Arrepentimientos». Los datos fiscales son de ejemplo.
- Módulo común en `fuentes/comercio/vb_comercio.js` con la configuración `fuentes/comercio/vb_comercio_cfg.js`; se aplica con `python3 fuentes/comercio/vb_comercio.py index.html` (incluido en el armado).

## V27.47 · Escanear con el celular y sin control de edad
- **📷 Escanear** (botón flotante en el panel, en celular y tablet): lee códigos de barras (EAN, Code 128, etc.) y QR con la cámara y escribe el código en el campo que estabas usando (Vender, stock, ticket, patente, DNI, socio, cliente…) y lo confirma con Enter. Si no hay campo elegido usa el buscador de la pantalla. Linterna si el equipo la tiene y carga manual de respaldo. En Chrome/Android usa el lector del navegador; en iPhone carga un lector alternativo.
- **Sin verificación de edad ni horario de venta de alcohol** en la tienda online de las demos (queda solo en AlmacenRAVE). Se aplica en el armado (`vb_comercio.py`); para conservarla: `VB_EDAD=1`. La leyenda legal «Prohibida su venta a menores de 18 años» se mantiene donde hay bebidas alcohólicas (Ley 24.788).

## V27.49 · Botones flotantes ordenados
- Escanear 📷, Cobros 💸, «Cómo probar la demo» 💡 y el Asistente van en **una sola columna** abajo a la derecha, por encima de la barra inferior del celular y de la barra «Ver ticket y cobrar».
- En el celular son botones redondos de 44 px; se esconden mientras se desplaza la pantalla y mientras hay un diálogo abierto, y la página deja espacio abajo para que nada quede tapado. En compu el escáner aparece sólo en equipos táctiles.

## V27.49 · Vender más limpio
- **Renglón compacto:** nombre, cantidad con − y +, precio e importe en una línea; la categoría del renglón se oculta.
- **Fraccionar** aparece sólo en el renglón que estás editando, detrás del botón ✂️ (abierto si el renglón ya está fraccionado).
- **Compu:** el ticket es una columna fija; si hay muchos renglones se desplazan ellos y el **Total y «Cobrar» quedan siempre a la vista**.
- **Más acciones** (presupuesto, envío, ingreso y egreso de efectivo, pantalla del cliente, tickets en espera) plegadas debajo de «Cobrar».
- **Celular:** teclas F1–F12 y rubros en una fila deslizable, sin el texto de ayuda ni los avisos de impresora y lector, y barra «Ver ticket y cobrar» con el total.

## V27.49 · Mismo orden en todas las demos
- Al entrar al panel se abre **Resumen con «¿Qué querés hacer?»** (también en Centro de Salud y Gimnasio, que abrían en su tablero; el tablero sigue primero en su sección).
- El menú usa los mismos nombres: la web pública se llama **Tienda online**, **Carta online** (gastronomía), **Turnero online** (spa y salud) o **Web del gimnasio**; «Launch pad» pasa a **Primeros pasos**; la sección de clientes es **Clientes y fidelidad**; en Salud, **Gestión de caja** va primero en «Ventas y caja».

## V27.49 · Caja del día con movimiento y listas cómodas en el celular
- En la demo, la **caja abierta arranca a la mañana** y las ventas de ejemplo de hoy quedan dentro del turno, con un ingreso y un egreso de ejemplo: «Gestión de caja» muestra ventas, ticket promedio y efectivo esperado en lugar de ceros. Se hace una sola vez por juego de datos de ejemplo y nunca toca ventas reales.
- En el celular, las pestañas de categorías (Stock, Precios…) van en una fila deslizable en lugar de ocupar media pantalla.

## V27.49 · Productos sin foto con ícono
- En Vender, los productos que no tienen foto muestran un **ícono del producto sobre un color suave** (🧉 yerba, 🍷 vino, ⌚ reloj, 🧢 gorra…) en lugar del carrito gris. Si no hay ícono para ese producto, va la inicial. Es sólo visual: no cambia los datos.

## V27.64 · estética final de Vincular Business (06/12/2026)
- Negro y naranja como el resto de las demos; Configuración por secciones con **Funciones** que se prenden y apagan. Plan VB Pro (sistema personalizado al rubro). No cambia ninguna función.
- Se aplica con `python3 <AlmacenRAVE>/tools/demos/vb_final.py pro index.html` (idempotente).

## V27.74 · listas nuevas, Vender con cantidad y acceso por el logo (19/12/2026)
- **Listas** con el diseño nuevo de Vincular Business: «Filtrar», «Columnas» y «Fecha» al lado del buscador, paginado abajo (filas por página), columnas que se ocultan y se recuerdan, iniciales del nombre y botón de WhatsApp.
- **Vender:** se elige el artículo, el cursor pasa a la cantidad y con Enter vuelve a «Buscar». Con el lector de código suma 1 y sigue.
- **Periféricos y ticket:** «¿Qué querés configurar?» baja hasta la sección elegida e interruptores con su forma (balanza).
- **Para entrar al sistema:** doble clic en el logo de la web o «Acceso del equipo»; lo indica una franja chica abajo en la web (se puede cerrar). Sin claves: se elige el usuario.
- **Sin Centro Inteligente** en la demo (es del plan Pro y Total). «Menú y web» con Menú público y Legal.
- Se aplica sobre el `index.html` publicado con `python3 tools/vb_v2.py index.html` (kit en `tools/vb2_kit.js`, armado desde la fuente de AlmacenRAVE).
