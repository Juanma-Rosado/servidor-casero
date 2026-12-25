#!/bin/bash
# Genera las imágenes de la web a partir de las plantillas HTML de scripts/imagenes:
#
#  - web/portfolio/img/og.png              imagen al compartir la web (1200 × 630)
#  - web/portfolio/guia-dual-w11-mint/img/og.png  la de la guía de dual boot (1200 × 630)
#  - web/portfolio/guia-active-directory/img/og.png  la de la guía de Active Directory (1200 × 630)
#  - web/portfolio/guia-entidad-relacion/img/og.png  la del modelo entidad-relación (1200 × 630)
#  - web/portfolio/guia-diagrama-de-clases/img/og.png  la de los diagramas de clases (1200 × 630)
#  - web/portfolio/guia-subredes/img/og.png  la de subredes y VLSM (1200 × 630)
#  - web/portfolio/guia-git/img/og.png     la de la guía de Git (1200 × 630)
#  - web/portfolio/guia-ubuntu-server/img/og.png  la de Ubuntu Server (1200 × 630)
#  - web/portfolio/guia-java/img/og.png    la de la guía de Java (1200 × 630)
#  - web/portfolio/guia-html/img/og.png    la de la guía de HTML (1200 × 630)
#  - web/portfolio/guia-html/ejemplos/     fotos y PDF de los ejercicios de la guía de HTML
#  - web/portfolio/img/favicon-48.png      icono de la pestaña (48 × 48)
#  - web/portfolio/img/apple-touch-icon.png icono del iPhone (180 × 180, sin esquinas)
#  - web/portfolio/favicon.ico             el mismo icono de 48 en formato .ico
#
# Usa Microsoft Edge sin ventana (--headless) para hacer una captura de cada plantilla.
# Si cambias logo.svg u og.html, vuelve a ejecutarlo y publica la web.
#
# Uso (Git Bash, desde la raíz del repositorio):  scripts/generar-imagenes.sh

set -euo pipefail
raiz="$(cd "$(dirname "$0")/.." && pwd)"
plantillas="$(cygpath -m "$raiz/scripts/imagenes")"
carpetaImagenes="$raiz/web/portfolio/img"
edge="/c/Program Files (x86)/Microsoft/Edge/Application/msedge.exe"
# Perfil de Edge temporal, que se intenta borrar al terminar.
# Edge tarda unos segundos en soltar algunos ficheros: si no se pueden borrar, se quedan en la carpeta temporal
perfilEdge="$(mktemp -d)"
trap 'rm -rf "$perfilEdge" 2> /dev/null || true' EXIT

# Hace una captura de una plantilla: capturar PLANTILLA ANCHO ALTO DESTINO
capturar() {
  local plantilla="$1"
  local ancho="$2"
  local alto="$3"
  local destino="$4"
  # --allow-file-access-from-files deja cargar las fuentes desde el disco
  # --default-background-color=00000000 deja el fondo transparente (para las esquinas del icono)
  # --virtual-time-budget espera a que cargue todo; sin él, a veces salía el icono sin la J
  # --user-data-dir con un perfil aparte: si Edge ya está abierto, sin él no hace la captura
  # La extensión del destino (.png o .jpg) decide el formato de la captura
  local temporal="${destino%.*}-nueva.${destino##*.}"
  local segundos
  rm -f "$temporal"
  "$edge" --headless --disable-gpu --hide-scrollbars \
    --user-data-dir="$(cygpath -w "$perfilEdge/perfil")" \
    --allow-file-access-from-files \
    --virtual-time-budget=3000 \
    --default-background-color=00000000 \
    --window-size="$ancho,$alto" \
    --screenshot="$(cygpath -w "$temporal")" \
    "file:///$plantillas/$plantilla" > /dev/null 2>&1 || true
  # Si Edge sigue abierto de la captura anterior, el comando vuelve antes de guardar la imagen
  # y sin avisar de nada. Por eso la captura va a un archivo aparte y espero a que aparezca.
  for segundos in $(seq 1 20); do
    if [ -s "$temporal" ]; then
      # Un segundo más para que Edge termine de escribirla
      sleep 1
      mv "$temporal" "$destino"
      echo "  $(basename "$destino") ($ancho × $alto)"
      return
    fi
    sleep 1
  done
  echo "  ERROR: Edge no ha generado $destino" >&2
  exit 1
}

# Convierte una plantilla en PDF: imprimirPdf PLANTILLA DESTINO
imprimirPdf() {
  local plantilla="$1"
  local destino="$2"
  local temporal="${destino%.pdf}-nuevo.pdf"
  local segundos
  rm -f "$temporal"
  "$edge" --headless --disable-gpu     --user-data-dir="$(cygpath -w "$perfilEdge/perfil")"     --allow-file-access-from-files     --virtual-time-budget=3000     --no-pdf-header-footer     --print-to-pdf="$(cygpath -w "$temporal")"     "file:///$plantillas/$plantilla" > /dev/null 2>&1 || true
  # Igual que en las capturas: espero a que Edge termine de escribir el archivo
  for segundos in $(seq 1 20); do
    if [ -s "$temporal" ]; then
      sleep 1
      mv "$temporal" "$destino"
      echo "  $(basename "$destino")"
      return
    fi
    sleep 1
  done
  echo "  ERROR: Edge no ha generado $destino" >&2
  exit 1
}

# Un .ico puede llevar dentro un PNG tal cual: cabecera de 6 bytes,
# una entrada de 16 bytes con el tamaño y la posición, y después el PNG
crearIco() {
  python - "$carpetaImagenes/favicon-48.png" "$raiz/web/portfolio/favicon.ico" <<'EOF'
import struct
import sys

png = open(sys.argv[1], "rb").read()
cabecera = struct.pack("<HHH", 0, 1, 1)
entrada = struct.pack("<BBBBHHII", 48, 48, 0, 0, 1, 32, len(png), 6 + 16)
open(sys.argv[2], "wb").write(cabecera + entrada + png)
EOF
  echo "  favicon.ico (48 × 48)"
}

echo "== Generando imágenes"
capturar "og.html" 1200 630 "$carpetaImagenes/og.png"
capturar "og-guia-dual.html" 1200 630 "$raiz/web/portfolio/guia-dual-w11-mint/img/og.png"
mkdir -p "$raiz/web/portfolio/guia-active-directory/img"
capturar "og-guia-active-directory.html" 1200 630 "$raiz/web/portfolio/guia-active-directory/img/og.png"
mkdir -p "$raiz/web/portfolio/guia-entidad-relacion/img"
capturar "og-guia-entidad-relacion.html" 1200 630 "$raiz/web/portfolio/guia-entidad-relacion/img/og.png"
mkdir -p "$raiz/web/portfolio/guia-diagrama-de-clases/img"
capturar "og-guia-diagrama-de-clases.html" 1200 630 "$raiz/web/portfolio/guia-diagrama-de-clases/img/og.png"
mkdir -p "$raiz/web/portfolio/guia-subredes/img"
capturar "og-guia-subredes.html" 1200 630 "$raiz/web/portfolio/guia-subredes/img/og.png"
mkdir -p "$raiz/web/portfolio/guia-git/img"
capturar "og-guia-git.html" 1200 630 "$raiz/web/portfolio/guia-git/img/og.png"
mkdir -p "$raiz/web/portfolio/guia-ubuntu-server/img"
capturar "og-guia-ubuntu-server.html" 1200 630 "$raiz/web/portfolio/guia-ubuntu-server/img/og.png"
mkdir -p "$raiz/web/portfolio/guia-java/img"
capturar "og-guia-java.html" 1200 630 "$raiz/web/portfolio/guia-java/img/og.png"
mkdir -p "$raiz/web/portfolio/guia-html/img"
capturar "og-guia-html.html" 1200 630 "$raiz/web/portfolio/guia-html/img/og.png"
capturar "icono.html?tam=48" 48 48 "$carpetaImagenes/favicon-48.png"
capturar "icono.html?tam=180&cuadrado" 180 180 "$carpetaImagenes/apple-touch-icon.png"
crearIco

echo "== Recursos de los ejercicios de la guía de HTML"
ejemplosHtml="$raiz/web/portfolio/guia-html/ejemplos"
capturar "guia-html-heroe.html?n=1" 1200 400 "$ejemplosHtml/heroe1.jpg"
capturar "guia-html-heroe.html?n=2" 900 400 "$ejemplosHtml/heroe2.jpg"
capturar "guia-html-heroe.html?n=3" 600 400 "$ejemplosHtml/heroe3.jpg"
capturar "guia-html-cliente.html" 300 300 "$ejemplosHtml/cliente.jpg"
imprimirPdf "guia-html-documento.html?doc=documento" "$ejemplosHtml/documento.pdf"
imprimirPdf "guia-html-documento.html?doc=manual" "$ejemplosHtml/manual.pdf"
