# Avisa a Bing de las páginas que han cambiado, con IndexNow. Google no lo usa.
# De Bing sacan sus resultados otros buscadores, como DuckDuckGo.
#
# Mira en sitemap.xml qué páginas tienen la fecha de hoy y envía la lista.
# Lo llama publicar-web.sh al terminar, cuando la web ya está publicada.
#
# La clave no es un secreto: está también en un fichero de la web
# (https://juanmarosado.com/CLAVE.txt) y sirve para demostrar que el dominio es mío.
#
# Uso (desde la raíz del repositorio):
#   python scripts/avisar-buscadores.py              avisa de las páginas de hoy
#   python scripts/avisar-buscadores.py 2026-12-24   avisa de las cambiadas desde esa fecha
#   python scripts/avisar-buscadores.py --probar     solo enseña la lista, sin enviar nada

import json
import re
import sys
import urllib.error
import urllib.request
from datetime import date
from pathlib import Path

DOMINIO = "juanmarosado.com"
CLAVE = "0539d6039300067e8c17f57b1eb70a99"
SERVICIO = "https://api.indexnow.org/indexnow"
SITEMAP = Path(__file__).resolve().parent.parent / "web" / "portfolio" / "sitemap.xml"


# Las direcciones del sitemap cambiadas desde una fecha (en formato 2026-12-24)
def buscarCambiadas(desde):
  texto = SITEMAP.read_text(encoding="utf-8")
  paginas = re.findall(r"<loc>(.*?)</loc>\s*<lastmod>(.*?)</lastmod>", texto)
  return [direccion for direccion, fecha in paginas if fecha >= desde]


# Envía la lista y devuelve el código de la respuesta: 200 o 202 es que la ha aceptado
def enviar(direcciones):
  datos = {
    "host": DOMINIO,
    "key": CLAVE,
    "keyLocation": "https://%s/%s.txt" % (DOMINIO, CLAVE),
    "urlList": direcciones,
  }
  peticion = urllib.request.Request(
    SERVICIO,
    data=json.dumps(datos).encode("utf-8"),
    headers={"Content-Type": "application/json; charset=utf-8"},
  )
  try:
    with urllib.request.urlopen(peticion, timeout=20) as respuesta:
      return respuesta.status
  except urllib.error.HTTPError as error:
    return error.code


def main():
  soloProbar = "--probar" in sys.argv
  fechas = [argumento for argumento in sys.argv[1:] if not argumento.startswith("--")]
  desde = fechas[0] if fechas else date.today().isoformat()
  direcciones = buscarCambiadas(desde)
  if not direcciones:
    print("No hay páginas cambiadas desde el " + desde)
    return
  for direccion in direcciones:
    print("  " + direccion)
  if soloProbar:
    print("%d páginas. No se ha enviado nada." % len(direcciones))
    return
  codigo = enviar(direcciones)
  if codigo in (200, 202):
    print("Bing avisado de %d páginas (%d)" % (len(direcciones), codigo))
  else:
    print("Bing no ha aceptado el aviso: %d" % codigo)
    sys.exit(1)


main()
