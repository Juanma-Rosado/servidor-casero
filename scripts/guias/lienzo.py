# Lo que comparten los dibujos en SVG de las guías: líneas, textos y el tamaño del dibujo.
# Cada guía con dibujos tiene en su carpeta:
#  - dibujo.py: las piezas de su notación (entidades, clases, routers...).
#  - diagramas.py: los dibujos, uno por función.
#
# Las medidas van en píxeles.

from html import escape

TINTA = "#1f1d1a"
ACENTO = "#b0442a"
PAPEL = "#fdfcf9"
LETRA = "Verdana, 'DejaVu Sans', Arial, sans-serif"
MARGEN = 18


# Lo que ocupa un texto, a ojo: cada letra mide algo más de media altura
def anchoTexto(texto, tamano=14):
  return len(texto) * tamano * 0.62


class Lienzo:
  # Estilos propios de cada notación. Se añaden a los comunes
  estilos = ""
  # Los dibujos más estrechos se centran en un lienzo de este ancho.
  # La web estira los que miden menos de 460 y la letra saldría más grande que en los demás
  anchoMinimo = 0

  def __init__(self):
    self.lineas = []
    self.piezas = []
    self.textos = []
    self.puntos = []

  # Guarda hasta dónde llega el dibujo, para calcular luego el tamaño
  def ocupar(self, x1, y1, x2, y2):
    self.puntos += [(x1, y1), (x2, y2)]

  def medir(self, texto, tamano):
    return anchoTexto(texto, tamano)

  def linea(self, x1, y1, x2, y2, discontinua=False):
    trazo = ' stroke-dasharray="5 4"' if discontinua else ""
    self.lineas.append('<line x1="%g" y1="%g" x2="%g" y2="%g"%s/>' % (x1, y1, x2, y2, trazo))
    self.ocupar(min(x1, x2), min(y1, y2), max(x1, x2), max(y1, y2))

  def texto(self, x, y, contenido, ancla="middle", tamano=14, clase=""):
    ancho = self.medir(contenido, tamano)
    inicio = {"middle": x - ancho / 2, "start": x, "end": x - ancho}[ancla]
    extra = ' class="%s"' % clase if clase else ""
    self.textos.append(
      '<text x="%g" y="%g" text-anchor="%s" font-size="%g"%s>%s</text>'
      % (x, y, ancla, tamano, extra, escape(contenido))
    )
    self.ocupar(inicio, y - tamano, inicio + ancho, y + 4)

  # Una línea con esquinas
  def codo(self, puntos, discontinua=False):
    trazo = ' stroke-dasharray="5 4"' if discontinua else ""
    self.lineas.append('<polyline points="%s"%s/>' % (" ".join("%g,%g" % punto for punto in puntos), trazo))
    for x, y in puntos:
      self.ocupar(x, y, x, y)

  def crearSvg(self, titulo):
    xs = [x for x, _ in self.puntos]
    ys = [y for _, y in self.puntos]
    x, y = min(xs) - MARGEN, min(ys) - MARGEN
    ancho, alto = round(max(xs) - x + MARGEN), round(max(ys) - y + MARGEN)
    sobra = max(self.anchoMinimo - ancho, 0)
    x -= sobra / 2
    ancho += sobra
    svg = (
      '<svg xmlns="http://www.w3.org/2000/svg" viewBox="%g %g %d %d" width="%d" height="%d" role="img">\n'
      "<title>%s</title>\n"
      "<style>\n"
      "  line, polyline, path { fill: none; stroke: %s; stroke-width: 1.6; }\n"
      "  rect, polygon, circle { fill: %s; stroke: %s; stroke-width: 1.6; }\n"
      "  .lleno { fill: %s; stroke: %s; }\n"
      "  text { fill: %s; font-family: %s; }\n"
      "%s"
      "</style>\n"
      '<rect x="%g" y="%g" width="%d" height="%d" style="fill: %s; stroke: none"/>\n'
      % (x, y, ancho, alto, ancho, alto, escape(titulo), TINTA, PAPEL, TINTA, TINTA, TINTA, TINTA, LETRA, self.estilos, x, y, ancho, alto, PAPEL)
    )
    svg += "\n".join(self.lineas + self.piezas + self.textos) + "\n</svg>\n"
    return svg, ancho, alto


# Dibuja todos los diagramas de una guía. Cada función recibe un lienzo vacío
# y devuelve la descripción del dibujo, que se guarda en su <title>.
def dibujarTodos(diagramas, Diagrama, destino):
  destino.mkdir(parents=True, exist_ok=True)
  for nombre, dibujar in diagramas.items():
    diagrama = Diagrama()
    titulo = dibujar(diagrama)
    svg, ancho, alto = diagrama.crearSvg(titulo)
    (destino / (nombre + ".svg")).write_text(svg, encoding="utf-8", newline="\n")
    print("  %-26s %4d x %d" % (nombre, ancho, alto))
