# Dibuja diagramas entidad-relación en SVG con la notación que usamos en clase:
#  - entidad: rectángulo. Si es débil, doble rectángulo.
#  - relación: rombo. En las débiles lleva dentro una E o ID.
#  - atributo: una línea que acaba en un círculo.
#
# Las medidas van en píxeles. La x y la y de cada pieza son las de su centro.

from html import escape

TINTA = "#1f1d1a"
ACENTO = "#b0442a"
PAPEL = "#fdfcf9"
LETRA = "Verdana, 'DejaVu Sans', Arial, sans-serif"
ALTO_ENTIDAD = 40
RADIO = 6
MARGEN = 18


# Lo que ocupa un texto, a ojo: cada letra mide algo más de media altura
def anchoTexto(texto, tamano=14):
  return len(texto) * tamano * 0.62


class Diagrama:
  def __init__(self):
    self.lineas = []
    self.piezas = []
    self.textos = []
    self.puntos = []

  # Guarda hasta dónde llega el dibujo, para calcular luego el tamaño
  def ocupar(self, x1, y1, x2, y2):
    self.puntos += [(x1, y1), (x2, y2)]

  def linea(self, x1, y1, x2, y2, discontinua=False):
    trazo = ' stroke-dasharray="5 4"' if discontinua else ""
    self.lineas.append('<line x1="%g" y1="%g" x2="%g" y2="%g"%s/>' % (x1, y1, x2, y2, trazo))
    self.ocupar(min(x1, x2), min(y1, y2), max(x1, x2), max(y1, y2))

  def texto(self, x, y, contenido, ancla="middle", tamano=14, clase=""):
    ancho = anchoTexto(contenido, tamano)
    inicio = {"middle": x - ancho / 2, "start": x, "end": x - ancho}[ancla]
    extra = ' class="%s"' % clase if clase else ""
    self.textos.append(
      '<text x="%g" y="%g" text-anchor="%s" font-size="%g"%s>%s</text>'
      % (x, y, ancla, tamano, extra, escape(contenido))
    )
    self.ocupar(inicio, y - tamano, inicio + ancho, y + 4)

  def entidad(self, x, y, nombre, debil=False):
    ancho = max(96, anchoTexto(nombre) + 26)
    alto = ALTO_ENTIDAD
    self.piezas.append('<rect x="%g" y="%g" width="%g" height="%g"/>' % (x - ancho / 2, y - alto / 2, ancho, alto))
    if debil:
      self.piezas.append(
        '<rect x="%g" y="%g" width="%g" height="%g"/>'
        % (x - ancho / 2 - 5, y - alto / 2 - 5, ancho + 10, alto + 10)
      )
      # La de dentro se pinta encima de la de fuera
      self.piezas[-1], self.piezas[-2] = self.piezas[-2], self.piezas[-1]
    self.texto(x, y + 5, nombre)
    sobra = 5 if debil else 0
    self.ocupar(x - ancho / 2 - sobra, y - alto / 2 - sobra, x + ancho / 2 + sobra, y + alto / 2 + sobra)
    return {"x": x, "y": y, "ancho": ancho + 2 * sobra, "alto": alto + 2 * sobra}

  # letra: "E" o "ID" si la relación es débil
  def relacion(self, x, y, nombre, letra=""):
    lineas = nombre.split("\n")
    ancho = max(112, max(anchoTexto(linea, 13) for linea in lineas) * 1.32 + 38)
    alto = 66 if len(lineas) == 1 else 82
    if letra:
      alto += 14
    puntos = [(x - ancho / 2, y), (x, y - alto / 2), (x + ancho / 2, y), (x, y + alto / 2)]
    self.piezas.append('<polygon points="%s"/>' % " ".join("%g,%g" % punto for punto in puntos))
    primera = y + 5 - (len(lineas) - 1) * 8
    for posicion, linea in enumerate(lineas):
      self.texto(x, primera + posicion * 16 + (6 if letra else 0), linea, tamano=13)
    if letra:
      self.texto(x, y - alto / 2 + 23, letra, tamano=11, clase="marca")
    self.ocupar(x - ancho / 2, y - alto / 2, x + ancho / 2, y + alto / 2)
    return {"x": x, "y": y, "ancho": ancho, "alto": alto, "rombo": True}

  # Une dos piezas por el lado que toca y escribe la participación junto a la segunda
  def unir(self, relacion, entidad, participacion="", flecha=False):
    dx, dy = entidad["x"] - relacion["x"], entidad["y"] - relacion["y"]
    if abs(dx) >= abs(dy):
      signo = 1 if dx > 0 else -1
      x1, y1 = relacion["x"] + signo * relacion["ancho"] / 2, relacion["y"]
      x2, y2 = entidad["x"] - signo * entidad["ancho"] / 2, entidad["y"]
      xTexto, yTexto, ancla = x2 - signo * 14, y2 - 9, "end" if signo > 0 else "start"
    else:
      signo = 1 if dy > 0 else -1
      x1, y1 = relacion["x"], relacion["y"] + signo * relacion["alto"] / 2
      x2, y2 = entidad["x"], entidad["y"] - signo * entidad["alto"] / 2
      xTexto, yTexto, ancla = x2 + 9, y2 - signo * 12 + (5 if signo < 0 else 0), "start"
    self.linea(x1, y1, x2, y2)
    if flecha:
      self.punta(x1, y1, x2, y2)
    if participacion:
      self.texto(xTexto, yTexto, participacion, ancla, 13, "numero")

  # La punta de flecha de una línea que va de (x1, y1) a (x2, y2)
  def punta(self, x1, y1, x2, y2):
    largo = ((x2 - x1) ** 2 + (y2 - y1) ** 2) ** 0.5
    ux, uy = (x2 - x1) / largo, (y2 - y1) / largo
    xBase, yBase = x2 - ux * 10, y2 - uy * 10
    self.lineas.append(
      '<polygon class="lleno" points="%g,%g %g,%g %g,%g"/>'
      % (x2, y2, xBase - uy * 5, yBase + ux * 5, xBase + uy * 5, yBase - ux * 5)
    )

  # Una línea con esquinas, para las relaciones reflexivas
  def codo(self, puntos):
    self.lineas.append('<polyline points="%s"/>' % " ".join("%g,%g" % punto for punto in puntos))
    for x, y in puntos:
      self.ocupar(x, y, x, y)

  # lado: arriba, abajo, izquierda o derecha. sitio: lo que se separa del centro.
  # tipo: normal, clave, alternativa, parcial, opcional, derivado o multivaluado
  def atributo(self, pieza, lado, nombre, tipo="normal", sitio=0, largo=26):
    x, y = pieza["x"], pieza["y"]
    if lado in ("arriba", "abajo"):
      signo = -1 if lado == "arriba" else 1
      x1 = x2 = x + sitio
      # En un rombo la línea sale del borde inclinado
      hueco = pieza["alto"] / 2
      if "rombo" in pieza:
        hueco *= 1 - abs(sitio) / (pieza["ancho"] / 2)
      y1 = y + signo * hueco
      y2 = y + signo * (pieza["alto"] / 2 + largo)
      xTexto, yTexto, ancla = x2, y2 + (-RADIO - 6 if signo < 0 else RADIO + 15), "middle"
    else:
      signo = -1 if lado == "izquierda" else 1
      y1 = y2 = y + sitio
      x1 = x + signo * pieza["ancho"] / 2
      x2 = x1 + signo * largo
      xTexto, yTexto, ancla = x2 + signo * (RADIO + 5), y2 + 4, "start" if signo > 0 else "end"
    self.linea(x1, y1, x2, y2, tipo == "opcional")
    self.circulo(x2, y2, tipo)
    if tipo == "multivaluado":
      dx, dy = x2 - x1, y2 - y1
      distancia = abs(dx) + abs(dy)
      self.punta(x1, y1, x2 - dx / distancia * RADIO, y2 - dy / distancia * RADIO)
    self.texto(xTexto, yTexto, nombre, ancla, 12, "parcial" if tipo == "parcial" else "")
    return {"x": x2, "y": y2, "ancho": RADIO * 2, "alto": RADIO * 2}

  def circulo(self, x, y, tipo="normal"):
    clase = ' class="lleno"' if tipo == "clave" else ""
    trazo = ' stroke-dasharray="3 2"' if tipo == "derivado" else ""
    self.piezas.append('<circle cx="%g" cy="%g" r="%g"%s%s/>' % (x, y, RADIO, clase, trazo))
    if tipo == "alternativa":
      self.piezas.append(
        '<path class="lleno" d="M%g %g A%g %g 0 0 1 %g %g Z"/>' % (x, y - RADIO, RADIO, RADIO, x, y + RADIO)
      )
    self.ocupar(x - RADIO, y - RADIO, x + RADIO, y + RADIO)

  # El triángulo de una jerarquía, con sus subtipos debajo
  def jerarquia(self, supertipo, subtipos, exclusiva, total):
    x = supertipo["x"]
    abajo = supertipo["y"] + supertipo["alto"] / 2
    arriba = abajo + 38
    vertice = arriba + 38
    self.linea(x, abajo, x, arriba)
    if total:
      self.circulo(x, abajo + 19)
    self.piezas.append('<polygon points="%g,%g %g,%g %g,%g"/>' % (x - 36, arriba, x + 36, arriba, x, vertice))
    for subtipo in subtipos:
      self.linea(x, vertice, subtipo["x"], subtipo["y"] - subtipo["alto"] / 2)
    if exclusiva:
      self.arco(x - 58, vertice + 6, x, vertice + 40, x + 58, vertice + 6)

  def arco(self, x1, y1, xMedio, yMedio, x2, y2):
    self.lineas.append('<path d="M%g %g Q%g %g %g %g"/>' % (x1, y1, xMedio, yMedio, x2, y2))
    self.ocupar(x1, y1, x2, max(y1, y2))

  def crearSvg(self, titulo):
    xs = [x for x, _ in self.puntos]
    ys = [y for _, y in self.puntos]
    x, y = min(xs) - MARGEN, min(ys) - MARGEN
    ancho, alto = round(max(xs) - x + MARGEN), round(max(ys) - y + MARGEN)
    svg = (
      '<svg xmlns="http://www.w3.org/2000/svg" viewBox="%g %g %d %d" width="%d" height="%d" role="img">\n'
      "<title>%s</title>\n"
      "<style>\n"
      "  line, polyline, path { fill: none; stroke: %s; stroke-width: 1.6; }\n"
      "  rect, polygon, circle { fill: %s; stroke: %s; stroke-width: 1.6; }\n"
      "  .lleno { fill: %s; stroke: %s; }\n"
      "  text { fill: %s; font-family: %s; }\n"
      "  .numero, .marca { fill: %s; font-weight: bold; }\n"
      "  .parcial { text-decoration: underline; text-decoration-style: dashed; text-underline-offset: 3px; }\n"
      "</style>\n"
      '<rect x="%g" y="%g" width="%d" height="%d" style="fill: %s; stroke: none"/>\n'
      % (x, y, ancho, alto, ancho, alto, escape(titulo), TINTA, PAPEL, TINTA, TINTA, TINTA, TINTA, LETRA, ACENTO, x, y, ancho, alto, PAPEL)
    )
    svg += "\n".join(self.lineas + self.piezas + self.textos) + "\n</svg>\n"
    return svg, ancho, alto
