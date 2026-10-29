# Bazar Salta · Demo Sistema VB 26

Demo funcional en un solo archivo (`index.html`, HTML5 + JavaScript, sin dependencias) para **Bazar Salta**: artículos de temporada, bazar y electro de cocina, con venta por Tienda Nube y videos de TikTok.

Desarrollado por **Vincular Business**.

## Qué incluye
- **Menú público** (celular primero): catálogo con búsqueda y categorías, kits, tira de videos de TikTok con código, cuenta regresiva de temporada, carrito que arma el pedido por WhatsApp, Club de sellos, botón de arrepentimiento y botón de baja de servicio.
- **Panel del equipo** (`#acceso`): ventas en mostrador, pedidos, caja con arqueo ciego, inventario, proveedores, temporadas, kits, garantías y service, TikTok, Tienda Nube (simulada), inteligencia, clientes, club, cupones, personal, tareas, menú público, importar y exportar, roles y auditoría.

## Usuarios de prueba
| Usuario | PIN |
|---|---|
| ADMIN | 1234 |
| Supervisor | 1111 |
| Mostrador | 0000 |

## Datos: en blanco o de ejemplo
- Panel → **Configuración** → *Cargar datos de ejemplo* / *Dejar la demo en blanco*.
- Por enlace: `?demo=ejemplo` (restaura los datos de ejemplo) o `?demo=blank` (arranca en blanco).
- Los datos se guardan solo en el navegador (localStorage). Panel → Configuración → *Ejecutar pruebas* corre 21 pruebas de las reglas del negocio sin tocar los datos.

## Pendientes antes de usar con el cliente real
- El número de WhatsApp del comercio es un **marcador de ejemplo** (`5493870000000`): se cambia en Panel → Menú público.
- Dirección, redes y enlaces son de ejemplo.
- Los textos legales son de ejemplo: validar con asesoría legal antes de publicar.
- La facturación (ARCA) y las integraciones son simuladas.
