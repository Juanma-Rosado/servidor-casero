# Dibuja el árbol de carpetas de la guía de CMD, con el camino de una ruta relativa.
#
# Uso (desde la raíz del repositorio):
#   python scripts/guias/cmd/diagramas.py

import sys
from pathlib import Path

# lienzo.py está en la carpeta de arriba
sys.path.append(str(Path(__file__).resolve().parents[1]))
from lienzo import ACENTO, Lienzo, dibujarTodos

DESTINO = Path(__file__).resolve().parents[3] / "web" / "portfolio" / "guia-cmd" / "img"
ANCHO_CARPETA = 108
ALTO_CARPETA = 36


class Diagrama(Lienzo):
  anchoMinimo = 460
  estilos = (
    "  .carpeta { fill: #efe6d8; }\n"
    "  .resalta { fill: #e9bfb0; }\n"
    "  .nombre { font-weight: bold; }\n"
    "  line.camino { stroke: %s; stroke-width: 2.4; }\n"
    "  polygon.camino { fill: %s; stroke: %s; }\n"
    "  text.camino { fill: %s; font-weight: bold; }\n"
    % (ACENTO, ACENTO, ACENTO, ACENTO)
  )

  def carpeta(self, x, y, nombre, clase="carpeta"):
    self.piezas.append(
      '<rect class="%s" x="%g" y="%g" width="%d" height="%d"/>'
      % (clase, x - ANCHO_CARPETA / 2, y - ALTO_CARPETA / 2, ANCHO_CARPETA, ALTO_CARPETA)
    )
    self.texto(x, y + 5, nombre, tamano=13, clase="nombre")
    self.ocupar(x - ANCHO_CARPETA / 2, y - ALTO_CARPETA / 2, x + ANCHO_CARPETA / 2, y + ALTO_CARPETA / 2)

  # Una rama del árbol, de la carpeta de arriba a la de abajo
  def rama(self, x1, y1, x2, y2):
    self.linea(x1, y1 + ALTO_CARPETA / 2, x2, y2 - ALTO_CARPETA / 2)

  # Un paso del camino, con su texto al lado
  def paso(self, x1, y1, x2, y2, texto, xTexto, yTexto, ancla):
    largo = ((x2 - x1) ** 2 + (y2 - y1) ** 2) ** 0.5
    ux, uy = (x2 - x1) / largo, (y2 - y1) / largo
    baseX, baseY = x2 - ux * 11, y2 - uy * 11
    self.piezas.append('<line class="camino" x1="%g" y1="%g" x2="%g" y2="%g"/>' % (x1, y1, baseX, baseY))
    self.piezas.append(
      '<polygon class="camino" points="%g,%g %g,%g %g,%g"/>'
      % (x2, y2, baseX - uy * 5, baseY + ux * 5, baseX + uy * 5, baseY - ux * 5)
    )
    self.texto(xTexto, yTexto, texto, ancla=ancla, clase="camino")


def rutas(d):
  taller, clientes, drivers, facturas = (300, 0), (120, 95), (300, 95), (480, 95)
  c2025, c2026, red, video = (60, 190), (180, 190), (300, 190), (420, 190)
  for abajo in (clientes, drivers, facturas):
    d.rama(*taller, *abajo)
  for arriba, abajo in ((clientes, c2025), (clientes, c2026), (drivers, red), (drivers, video)):
    d.rama(*arriba, *abajo)
  for lugar, nombre in ((taller, "TALLER"), (clientes, "CLIENTES"), (drivers, "DRIVERS"), (facturas, "FACTURAS"), (c2025, "2025"), (video, "VIDEO")):
    d.carpeta(*lugar, nombre)
  d.carpeta(*red, "RED", "resalta")
  d.carpeta(*c2026, "2026", "resalta")
  d.paso(312, 170, 312, 115, "1. ..", 322, 148, "start")
  d.paso(312, 75, 312, 20, "2. ..", 322, 54, "start")
  d.paso(244, 12, 128, 75, "3. CLIENTES", 176, 32, "end")
  d.paso(136, 115, 188, 170, "4. 2026", 174, 140, "start")
  return "De RED a 2026 con la ruta relativa: se sube dos veces, hasta TALLER, y se baja por CLIENTES"


if __name__ == "__main__":
  dibujarTodos({"rutas": rutas}, Diagrama, DESTINO)
