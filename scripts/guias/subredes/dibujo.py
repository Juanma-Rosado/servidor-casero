# Las piezas de los dibujos de redes:
#  - bits: una fila de unos y ceros, con cada parte de un color.
#  - barra: las direcciones de una red, repartidas en trozos.
#  - router, red y enlace: el esquema de una red con varios routers.
#
# Las medidas van en píxeles.

import sys
from pathlib import Path

# lienzo.py está en la carpeta de arriba
sys.path.append(str(Path(__file__).resolve().parents[1]))
from lienzo import ACENTO, PAPEL, Lienzo

ANCHO_BIT = 17
ALTO_BIT = 25
HUECO_OCTETO = 11
RADIO_ROUTER = 24

# Lo que ocupa cada letra de Verdana, en partes de su tamaño
ESTRECHAS = "fijltrI.,:;/()-' "


class Diagrama(Lienzo):
  anchoMinimo = 460
  estilos = (
    "  .red { fill: #efe6d8; }\n"
    "  .subred { fill: #e9bfb0; }\n"
    "  .host { fill: %s; }\n"
    "  .libre { fill: %s; stroke-dasharray: 4 3; }\n"
    "  .nombre { font-weight: bold; }\n"
    "  .numero { fill: %s; font-weight: bold; }\n"
    "  .cifra { font-family: Consolas, 'DejaVu Sans Mono', monospace; }\n"
    "  .senal { stroke: %s; stroke-width: 1.2; }\n"
    % (PAPEL, PAPEL, ACENTO, ACENTO)
  )

  def medir(self, texto, tamano):
    return sum(0.42 if letra in ESTRECHAS else 0.66 for letra in texto) * tamano

  # Dibuja una fila de bits. partes dice cuántos son de cada tipo: [("red", 26), ("host", 6)]
  # Devuelve dónde empieza y dónde acaba cada parte
  def bits(self, x, y, binario, partes):
    tipos = [tipo for tipo, cuantos in partes for _ in range(cuantos)]
    limites = []
    for posicion, (bit, tipo) in enumerate(zip(binario, tipos)):
      izquierda = x + posicion * ANCHO_BIT + posicion // 8 * HUECO_OCTETO
      self.piezas.append(
        '<rect class="%s" x="%g" y="%g" width="%d" height="%d"/>' % (tipo, izquierda, y, ANCHO_BIT, ALTO_BIT)
      )
      self.textos.append(
        '<text class="cifra" x="%g" y="%g" text-anchor="middle" font-size="14">%s</text>' % (izquierda + ANCHO_BIT / 2, y + 17, bit)
      )
      self.ocupar(izquierda, y, izquierda + ANCHO_BIT, y + ALTO_BIT)
      if posicion == 0 or tipos[posicion - 1] != tipo:
        limites.append([izquierda, izquierda + ANCHO_BIT])
      limites[-1][1] = izquierda + ANCHO_BIT
    return limites

  # Una llave debajo de unos bits, con su explicación
  def llave(self, x1, x2, y, texto, clase=""):
    self.codo([(x1 + 1, y), (x1 + 1, y + 7), (x2 - 1, y + 7), (x2 - 1, y)])
    self.texto((x1 + x2) / 2, y + 24, texto, tamano=13, clase=clase)

  # Un trozo de una barra, con uno o dos renglones dentro
  def trozo(self, x, y, ancho, alto, clase, renglones=()):
    self.piezas.append('<rect class="%s" x="%g" y="%g" width="%g" height="%g"/>' % (clase, x, y, ancho, alto))
    inicio = y + alto / 2 + 5 - (len(renglones) - 1) * 9
    for posicion, renglon in enumerate(renglones):
      self.texto(x + ancho / 2, inicio + posicion * 18, renglon, tamano=13, clase="nombre" if posicion == 0 else "")
    self.ocupar(x, y, x + ancho, y + alto)

  def senal(self, x1, y1, x2, y2):
    self.lineas.append('<line class="senal" x1="%g" y1="%g" x2="%g" y2="%g"/>' % (x1, y1, x2, y2))
    self.ocupar(min(x1, x2), min(y1, y2), max(x1, x2), max(y1, y2))

  def router(self, x, y, nombre):
    self.piezas.append('<circle class="subred" cx="%g" cy="%g" r="%g"/>' % (x, y, RADIO_ROUTER))
    self.texto(x, y + 5, nombre, clase="nombre")
    self.ocupar(x - RADIO_ROUTER, y - RADIO_ROUTER, x + RADIO_ROUTER, y + RADIO_ROUTER)
    return {"x": x, "y": y, "ancho": RADIO_ROUTER * 2, "alto": RADIO_ROUTER * 2}

  def red(self, x, y, nombre, direccion, clase="red"):
    ancho = max(self.medir(nombre, 13) * 1.1, self.medir(direccion, 13)) + 26
    self.trozo(x - ancho / 2, y, ancho, 50, clase, [nombre, direccion])
    return {"x": x, "y": y + 25, "ancho": ancho, "alto": 50}

  # Une dos piezas. cerca lleva el final de la IP de cada extremo, y texto, la red del enlace
  def enlace(self, a, b, cerca=("", ""), texto=""):
    if a["y"] == b["y"]:
      x1, x2, y = a["x"] + a["ancho"] / 2, b["x"] - b["ancho"] / 2, a["y"]
      self.linea(x1, y, x2, y)
      if texto:
        self.texto((x1 + x2) / 2, y - 24, texto, tamano=13)
      self.texto(x1 + 5, y - 6, cerca[0], "start", 13, "numero")
      self.texto(x2 - 5, y - 6, cerca[1], "end", 13, "numero")
      return
    y1, y2 = a["y"] + a["alto"] / 2, b["y"] - b["alto"] / 2
    self.linea(a["x"], y1, a["x"], y2)
    if cerca[0]:
      self.texto(a["x"] + 8, y1 + 16, cerca[0], "start", 13, "numero")
    if cerca[1]:
      self.texto(a["x"] + 8, y2 - 7, cerca[1], "start", 13, "numero")
    if texto:
      self.texto(a["x"] + 8, (y1 + y2) / 2 + 5, texto, "start", 13)
