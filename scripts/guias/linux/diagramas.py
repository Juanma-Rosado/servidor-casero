# Dibuja los dos diagramas de la guía de Linux:
#  - rutas: el árbol de carpetas, con el camino de una ruta relativa.
#  - permisos: las letras de ls -l por partes, con lo que vale cada una.
#
# Uso (desde la raíz del repositorio):
#   python scripts/guias/linux/diagramas.py

import sys
from pathlib import Path

# lienzo.py está en la carpeta de arriba
sys.path.append(str(Path(__file__).resolve().parents[1]))
from lienzo import ACENTO, Lienzo, dibujarTodos

DESTINO = Path(__file__).resolve().parents[3] / "web" / "portfolio" / "guia-linux" / "img"
ANCHO_CARPETA = 108
ALTO_CARPETA = 36
ANCHO_LETRA = 32
ALTO_LETRA = 38
VALORES = {"r": 4, "w": 2, "x": 1}


class Diagrama(Lienzo):
  anchoMinimo = 460
  estilos = (
    "  .carpeta { fill: #efe6d8; }\n"
    "  .resalta { fill: #e9bfb0; }\n"
    "  .nombre { font-weight: bold; }\n"
    "  .terminal { font-family: Consolas, 'DejaVu Sans Mono', 'Courier New', monospace; font-weight: bold; }\n"
    "  line.camino { stroke: %s; stroke-width: 2.4; }\n"
    "  polygon.camino { fill: %s; stroke: %s; }\n"
    "  text.camino { fill: %s; font-weight: bold; }\n"
    % (ACENTO, ACENTO, ACENTO, ACENTO)
  )

  # Un rectángulo con su texto en el centro
  def caja(self, x, y, ancho, alto, texto, clase, claseTexto, tamano):
    self.piezas.append('<rect class="%s" x="%g" y="%g" width="%g" height="%g"/>' % (clase, x, y, ancho, alto))
    self.texto(x + ancho / 2, y + alto / 2 + tamano * 0.36, texto, tamano=tamano, clase=claseTexto)
    self.ocupar(x, y, x + ancho, y + alto)

  def carpeta(self, x, y, nombre, clase="carpeta"):
    self.caja(x - ANCHO_CARPETA / 2, y - ALTO_CARPETA / 2, ANCHO_CARPETA, ALTO_CARPETA, nombre, clase, "nombre", 13)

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

  # Tres letras con su nombre encima, y debajo la suma y la cifra que sale
  def trio(self, x, nombre, letras):
    centro = x + ANCHO_LETRA * 1.5
    sumandos = [VALORES[letra] for letra in letras if letra != "-"]

    self.texto(centro, -12, nombre, clase="nombre")
    for posicion, letra in enumerate(letras):
      clase = "carpeta" if letra == "-" else "resalta"
      self.caja(x + posicion * ANCHO_LETRA, 0, ANCHO_LETRA, ALTO_LETRA, letra, clase, "terminal", 22)
    self.texto(centro, 60, " + ".join(str(valor) for valor in sumandos))
    self.caja(centro - ANCHO_LETRA / 2, 72, ANCHO_LETRA, ALTO_LETRA, str(sum(sumandos)), "resalta", "terminal", 24)


def rutas(d):
  tienda, fotos, facturas, proveedores = (220, 0), (70, 95), (220, 95), (370, 95)
  c2025, c2026 = (310, 190), (430, 190)
  for abajo in (fotos, facturas, proveedores):
    d.rama(*tienda, *abajo)
  for abajo in (c2025, c2026):
    d.rama(*proveedores, *abajo)
  for lugar, nombre in ((tienda, "tienda"), (facturas, "facturas"), (proveedores, "proveedores"), (c2025, "2025")):
    d.carpeta(*lugar, nombre)
  d.carpeta(*fotos, "fotos", "resalta")
  d.carpeta(*c2026, "2026", "resalta")
  d.paso(62, 75, 164, 10, "1. ..", 100, 36, "end")
  d.paso(276, 10, 378, 75, "2. proveedores", 340, 36, "start")
  d.paso(386, 115, 438, 170, "3. 2026", 424, 140, "start")
  return "De fotos a 2026 con la ruta relativa: se sube una vez, hasta tienda, y se baja por proveedores"


# Es más estrecho que el otro para que en el móvil se vea entero, sin moverlo de lado
def permisos(d):
  d.anchoMinimo = 0
  d.texto(ANCHO_LETRA / 2, -12, "tipo", clase="nombre")
  d.caja(0, 0, ANCHO_LETRA, ALTO_LETRA, "-", "carpeta", "terminal", 22)
  d.texto(ANCHO_LETRA / 2, 60, "fichero", tamano=12)
  d.trio(48, "dueño", "rwx")
  d.trio(158, "grupo", "r-x")
  d.trio(268, "otros", "r--")
  return "Los permisos -rwxr-xr-- por partes: el guion es un fichero, el dueño tiene 7, el grupo 5 y los otros 4"


if __name__ == "__main__":
  dibujarTodos({"rutas": rutas, "permisos": permisos}, Diagrama, DESTINO)
