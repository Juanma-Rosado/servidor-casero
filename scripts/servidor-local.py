# Sirve web/portfolio en http://127.0.0.1:8765 con las mismas cabeceras de seguridad que nginx.
#
# Las CSP se leen de vm103-profesional/stacks/portfolio/default.conf: la general y la de
# /guia-html/ejemplos/. Así se puede probar en local si algo choca con la CSP antes de publicar.
#
# Uso (desde la raíz del repositorio):  python scripts/servidor-local.py
# Si otro programa ya usa el puerto 8765, se elige otro con la variable PORT:
#   PORT=8766 python scripts/servidor-local.py

import os
import re
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

raiz = Path(__file__).resolve().parent.parent
configuracion = (raiz / "vm103-profesional" / "stacks" / "portfolio" / "default.conf").read_text(encoding="utf-8")


# Devuelve las cabeceras add_header de un trozo de la configuración de nginx
def leerCabeceras(texto):
  return re.findall(r'add_header ([\w-]+) "([^"]*)" always;', texto)


# La parte de la carpeta de ejemplos va entre su location y la llave que la cierra
inicioEjemplos = configuracion.index("location ^~ /guia-html/ejemplos/")
finEjemplos = configuracion.index("}", inicioEjemplos)
cabecerasEjemplos = leerCabeceras(configuracion[inicioEjemplos:finEjemplos])
cabecerasGenerales = leerCabeceras(configuracion[:inicioEjemplos].split("server {", 1)[1])


class ManejadorConCabeceras(SimpleHTTPRequestHandler):
  """Como el servidor de Python, pero añade las cabeceras de nginx según la carpeta."""

  def end_headers(self):
    cabeceras = cabecerasEjemplos if self.path.startswith("/guia-html/ejemplos/") else cabecerasGenerales
    for nombre, valor in cabeceras:
      self.send_header(nombre, valor)
    super().end_headers()


puerto = int(os.environ.get("PORT", "8765"))
manejador = partial(ManejadorConCabeceras, directory=str(raiz / "web" / "portfolio"))
servidor = ThreadingHTTPServer(("127.0.0.1", puerto), manejador)
print(f"Sirviendo web/portfolio en http://127.0.0.1:{puerto} con las cabeceras de nginx")
servidor.serve_forever()
