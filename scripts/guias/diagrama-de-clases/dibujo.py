# Dibuja diagramas de clases UML en SVG, como los que hacemos en clase con Modelio:
#  - clase: rectángulo con tres partes (nombre, atributos y métodos).
#  - agregación: rombo blanco en el todo. Composición: rombo negro.
#  - herencia: triángulo blanco en la superclase. Si es una interfaz, la línea es discontinua.
#
# Las medidas van en píxeles. En cada clase, la x es la de su centro y la y la de arriba.

import sys
from pathlib import Path

# lienzo.py está en la carpeta de arriba
sys.path.append(str(Path(__file__).resolve().parents[1]))
from lienzo import ACENTO, PAPEL, TINTA, Lienzo

ALTO_LINEA = 19
LARGO_ROMBO = 22
LARGO_TRIANGULO = 15

# Lo que ocupa cada letra de Verdana, en partes de su tamaño
ANCHOS = [
  ("il'", 0.28),
  ("fjtI., |", 0.38),
  ("r:;()[]-!/", 0.46),
  ("cszJ", 0.53),
  ("wMW+=~#<>", 0.88),
  ("m", 0.98),
]


def anchoLetra(letra):
  for letras, ancho in ANCHOS:
    if letra in letras:
      return ancho
  return 0.73 if letra.isupper() else 0.635


class Diagrama(Lienzo):
  anchoMinimo = 460
  estilos = (
    "  .cabecera { fill: #efe6d8; }\n"
    "  .hueco { fill: %s; }\n"
    "  .nombre { font-weight: bold; }\n"
    "  .numero { fill: %s; font-weight: bold; }\n"
    "  .cursiva { font-style: italic; }\n"
    "  .aviso { stroke: %s; stroke-width: 1.2; }\n"
    % (PAPEL, ACENTO, ACENTO)
  )

  def medir(self, texto, tamano):
    return sum(anchoLetra(letra) for letra in texto) * tamano

  # Sin atributos ni métodos solo se dibuja el nombre.
  # Si tiene atributos pero no métodos, la parte de abajo sale vacía, como en Modelio.
  def clase(self, x, y, nombre, atributos=(), metodos=(), interfaz=False, ancho=0):
    renglones = list(atributos) + list(metodos)
    ancho = max([ancho, 92, self.medir(nombre, 14) * 1.12 + 28] + [self.medir(renglon, 13) + 22 for renglon in renglones])
    izquierda = x - ancho / 2
    altoNombre = 46 if interfaz else 32
    partes = [altoNombre]
    if renglones:
      partes += [max(len(atributos), 0.4) * ALTO_LINEA + 10, max(len(metodos), 0.4) * ALTO_LINEA + 10]
    # Una interfaz no guarda datos: se salta la parte de los atributos
    if interfaz and not atributos and renglones:
      partes.pop(1)
    alto = sum(partes)
    self.piezas.append('<rect class="hueco" x="%g" y="%g" width="%g" height="%g"/>' % (izquierda, y, ancho, alto))
    self.piezas.append('<rect class="cabecera" x="%g" y="%g" width="%g" height="%g"/>' % (izquierda, y, ancho, altoNombre))
    if interfaz:
      self.texto(x, y + 18, "«interface»", tamano=12, clase="cursiva")
    self.texto(x, y + altoNombre - 11, nombre, clase="nombre")
    base = y + altoNombre
    for grupo in ([metodos] if interfaz and not atributos else [atributos, metodos]):
      if not renglones:
        break
      if base > y + altoNombre:
        self.piezas.append('<line x1="%g" y1="%g" x2="%g" y2="%g"/>' % (izquierda, base, izquierda + ancho, base))
      for posicion, renglon in enumerate(grupo):
        self.texto(izquierda + 10, base + 18 + posicion * ALTO_LINEA, renglon, "start", 13)
      base += max(len(grupo), 0.4) * ALTO_LINEA + 10
    self.ocupar(izquierda, y, izquierda + ancho, y + alto)
    return {"x": x, "y": y, "ancho": ancho, "alto": alto, "izquierda": izquierda, "derecha": izquierda + ancho, "abajo": y + alto}

  # Un punto del borde de una clase. sitio va de 0 a 1: 0.5 es el centro del lado
  def borde(self, clase, lado, sitio=0.5):
    if lado in ("arriba", "abajo"):
      return clase["izquierda"] + clase["ancho"] * sitio, clase["y"] if lado == "arriba" else clase["abajo"]
    return clase["izquierda"] if lado == "izquierda" else clase["derecha"], clase["y"] + clase["alto"] * sitio

  # El camino recto entre dos clases. en: la altura de la línea (o su x, si es vertical)
  def caminoRecto(self, a, b, en=None):
    if a["derecha"] <= b["izquierda"] or b["derecha"] <= a["izquierda"]:
      if en is None:
        en = (max(a["y"], b["y"]) + min(a["abajo"], b["abajo"])) / 2
      if a["x"] < b["x"]:
        return [(a["derecha"], en), (b["izquierda"], en)]
      return [(a["izquierda"], en), (b["derecha"], en)]
    if en is None:
      en = (max(a["izquierda"], b["izquierda"]) + min(a["derecha"], b["derecha"])) / 2
    if a["y"] < b["y"]:
      return [(en, a["abajo"]), (en, b["y"])]
    return [(en, a["y"]), (en, b["abajo"])]

  # Une dos clases. Todo lo que va por parejas es primero lo de a y luego lo de b.
  #  - tipo: asociacion, agregacion o composicion (el todo es a), herencia o realizacion (la de arriba es b)
  #  - cuantos: la multiplicidad de cada lado
  #  - papeles: el nombre de cada lado
  #  - navegable: "a", "b" o "ab", los lados que llevan flecha
  #  - puntos: el camino, si no es una línea recta
  # Devuelve el punto de en medio, para colgar de él una clase asociativa
  def relacion(self, a, b, tipo="asociacion", cuantos=("", ""), nombre="", papeles=("", ""), navegable="", en=None, puntos=None, tramo=None):
    puntos = puntos or self.caminoRecto(a, b, en)
    self.codo(puntos, discontinua=tipo == "realizacion")
    sobraA = sobraB = 0
    if tipo in ("agregacion", "composicion"):
      self.rombo(puntos[0], puntos[1], tipo == "composicion")
      sobraA = LARGO_ROMBO
    if tipo in ("herencia", "realizacion"):
      self.triangulo(puntos[-2], puntos[-1])
    if "a" in navegable:
      self.flecha(puntos[1], puntos[0])
      sobraA = max(sobraA, 10)
    if "b" in navegable:
      self.flecha(puntos[-2], puntos[-1])
      sobraB = 10
    self.rotular(puntos[0], puntos[1], cuantos[0], papeles[0], sobraA)
    self.rotular(puntos[-1], puntos[-2], cuantos[1], papeles[1], sobraB)
    # El nombre va en el tramo más largo
    tramos = list(zip(puntos, puntos[1:]))
    if tramo is None:
      tramo = max(range(len(tramos)), key=lambda n: abs(tramos[n][0][0] - tramos[n][1][0]) + abs(tramos[n][0][1] - tramos[n][1][1]))
    (x1, y1), (x2, y2) = tramos[tramo]
    medio = ((x1 + x2) / 2, (y1 + y2) / 2)
    if nombre and y1 == y2:
      self.texto(medio[0], y1 - 9, nombre, tamano=13)
    elif nombre:
      self.texto(x1 + 9, medio[1] + 5, nombre, "start", 13)
    return medio

  # La multiplicidad va debajo de la línea y el papel, encima. En una vertical, a los lados
  def rotular(self, punto, siguiente, cuantos, papel, sobra):
    x, y = punto
    if y == siguiente[1]:
      signo = 1 if siguiente[0] > x else -1
      ancla = "start" if signo > 0 else "end"
      xTexto = x + signo * 7
      if cuantos:
        self.texto(xTexto, y + 18, cuantos, ancla, 13, "numero")
      if papel:
        self.texto(xTexto, y - 9 if not sobra else y - 11, papel, ancla, 12, "cursiva")
    else:
      yTexto = y + 19 if siguiente[1] > y else y - 10
      if cuantos:
        self.texto(x + 11, yTexto, cuantos, "start", 13, "numero")
      if papel:
        self.texto(x - 11, yTexto, papel, "end", 12, "cursiva")

  # Los adornos se dibujan en el primer punto, mirando al segundo
  def direccion(self, desde, hasta):
    dx, dy = hasta[0] - desde[0], hasta[1] - desde[1]
    largo = (dx * dx + dy * dy) ** 0.5
    return dx / largo, dy / largo

  def rombo(self, punto, siguiente, relleno):
    ux, uy = self.direccion(punto, siguiente)
    x, y = punto
    medioX, medioY = x + ux * LARGO_ROMBO / 2, y + uy * LARGO_ROMBO / 2
    puntos = [
      (x, y),
      (medioX - uy * 6.5, medioY + ux * 6.5),
      (x + ux * LARGO_ROMBO, y + uy * LARGO_ROMBO),
      (medioX + uy * 6.5, medioY - ux * 6.5),
    ]
    self.piezas.append(
      '<polygon class="%s" points="%s"/>' % ("lleno" if relleno else "hueco", " ".join("%g,%g" % p for p in puntos))
    )

  def triangulo(self, anterior, punta):
    ux, uy = self.direccion(anterior, punta)
    x, y = punta
    baseX, baseY = x - ux * LARGO_TRIANGULO, y - uy * LARGO_TRIANGULO
    self.piezas.append(
      '<polygon class="hueco" points="%g,%g %g,%g %g,%g"/>' % (x, y, baseX - uy * 9, baseY + ux * 9, baseX + uy * 9, baseY - ux * 9)
    )

  def flecha(self, anterior, punta):
    ux, uy = self.direccion(anterior, punta)
    x, y = punta
    baseX, baseY = x - ux * 11, y - uy * 11
    self.piezas.append(
      '<polyline points="%g,%g %g,%g %g,%g"/>' % (baseX - uy * 6, baseY + ux * 6, x, y, baseX + uy * 6, baseY - ux * 6)
    )

  # Varias clases que salen de la misma. Las líneas se juntan antes de llegar al triángulo
  def jerarquia(self, padre, hijas, tipo="herencia", altura=None):
    x, abajo = padre["x"], padre["abajo"]
    altura = altura or abajo + 34
    for hija in hijas:
      self.codo([(x, abajo + LARGO_TRIANGULO), (x, altura), (hija["x"], altura), (hija["x"], hija["y"])], tipo == "realizacion")
    self.triangulo((x, altura), (x, abajo))

  # Una relación de la clase con ella misma, en la esquina de arriba a la derecha
  def reflexiva(self, clase, nombre, cuantos, papeles=("", ""), largo=56):
    x, y = clase["derecha"], clase["y"]
    puntos = [(x - 34, y), (x - 34, y - 36), (x + largo, y - 36), (x + largo, y + 34), (x, y + 34)]
    self.codo(puntos)
    self.rotular(puntos[0], puntos[1], cuantos[0], papeles[0], 0)
    self.rotular(puntos[-1], puntos[-2], cuantos[1], papeles[1], 0)
    if nombre:
      self.texto((x - 34 + x + largo) / 2, y - 45, nombre, tamano=13)
    return x + largo, y - 1

  # La línea discontinua que une una clase asociativa con su relación
  def colgar(self, clase, punto):
    x, y = punto
    if clase["izquierda"] < x < clase["derecha"]:
      self.linea(x, y, x, clase["y"] if clase["y"] > y else clase["abajo"], True)
    else:
      self.linea(x, y, clase["izquierda"] if clase["x"] > x else clase["derecha"], y, True)

  # El rombo que une tres clases, con el nombre debajo o al lado
  def ternaria(self, x, y):
    self.piezas.append('<polygon class="hueco" points="%g,%g %g,%g %g,%g %g,%g"/>' % (x - 24, y, x, y - 17, x + 24, y, x, y + 17))
    self.ocupar(x - 24, y - 17, x + 24, y + 17)
    return {"x": x, "y": y - 17, "ancho": 48, "alto": 34, "izquierda": x - 24, "derecha": x + 24, "abajo": y + 17}

  # Una explicación al lado del dibujo, con una línea hasta lo que señala
  def senal(self, x1, y1, x2, y2, textos):
    self.lineas.append('<line class="aviso" x1="%g" y1="%g" x2="%g" y2="%g"/>' % (x1, y1, x2, y2))
    self.ocupar(min(x1, x2), min(y1, y2), max(x1, x2), max(y1, y2))
    for posicion, texto in enumerate(textos):
      self.texto(x2 + 8, y2 + 5 + posicion * 17, texto, "start", 13, "nombre" if posicion == 0 and len(textos) > 1 else "")
