#!/bin/sh
# Arma index.html de Bazar Salta: misma base que Accesorios para Ellos (Sistema VB V27 desde AlmacenRAVE/fuente →
# build_newlook.py → patch_ur.py + patch_ape.py, con el frente de tienda fx_front) y encima fuentes/patch_bazar.py
# (catálogo de bazar, cocina, electro y temporada, textos, colores y logos).
# APE = repositorio Accesorios para Ellos · BASE = salida de build_newlook.py
set -e
cd "$(dirname "$0")"
APE=${APE:-/home/claude/accesoriosparaellos}
BASE=${BASE:-/home/claude/newlook-build/out/index.html}
cp "$BASE" index.html
FX_CFG="$PWD/fuentes/fx_cfg_bazar.js" python3 "$APE/fuentes/patch_ur.py" index.html
python3 "$APE/fuentes/patch_ape.py" index.html
python3 fuentes/patch_bazar.py index.html
VER=$(grep -o '"ver": "[^"]*"' index.html | head -1 | cut -d'"' -f4)
APE="$APE" python3 fuentes/pwa_bazar.py . "bazar $VER · armado $(date -u +%Y%m%d%H%M)"
python3 fuentes/comercio/vb_comercio.py index.html
