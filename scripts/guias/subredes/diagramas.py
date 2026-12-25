# Los dibujos de la guía de subredes.
# Cada función dibuja uno y se guarda en web/portfolio/guia-subredes/img/.
#
# Uso (desde la raíz del repositorio):
#   python scripts/guias/subredes/diagramas.py

import ipaddress
from pathlib import Path

from dibujo import ALTO_BIT, ANCHO_BIT, HUECO_OCTETO, Diagrama
from lienzo import dibujarTodos

DESTINO = Path(__file__).resolve().parents[3] / "web" / "portfolio" / "guia-subredes" / "img"


# "192.168.10.77" → sus 32 bits seguidos
def pasarABits(direccion):
  return format(int(ipaddress.ip_address(direccion)), "032b")


# El número de cada octeto, encima de sus bits
def rotularOctetos(d, x, y, direccion):
  for posicion, octeto in enumerate(direccion.split(".")):
    centro = x + posicion * (8 * ANCHO_BIT + HUECO_OCTETO) + 4 * ANCHO_BIT
    d.texto(centro, y, octeto, clase="nombre")


def ipYMascara(d):
  partes = [("red", 26), ("host", 6)]
  rotularOctetos(d, 0, 0, "192.168.10.77")
  d.texto(-14, 26, "IP", "end", 13)
  red, host = d.bits(0, 9, pasarABits("192.168.10.77"), partes)
  d.texto(-14, 26 + ALTO_BIT + 6, "Máscara", "end", 13)
  d.bits(0, 9 + ALTO_BIT + 6, "1" * 26 + "0" * 6, partes)
  abajo = 9 + 2 * ALTO_BIT + 12
  d.llave(red[0], red[1], abajo, "26 bits de red")
  d.llave(host[0], host[1], abajo, "6 bits de host")
  return "La dirección 192.168.10.77 con máscara /26 en binario: 26 bits de red y 6 bits de host"


def rectaDe64(d):
  for posicion in range(4):
    x = posicion * 150
    clase = "subred" if posicion == 1 else "red"
    d.trozo(x, 0, 150, 48, clase, ["192.168.10.%d" % (posicion * 64), "del %d al %d" % (posicion * 64, posicion * 64 + 63)])
  x = 150 + 13 / 64 * 150
  d.senal(x, 48, x, 74)
  d.texto(x, 90, "aquí está la .77", tamano=13, clase="numero")
  return "Las cuatro redes /26 de 192.168.10.0: empiezan en 0, 64, 128 y 192, y la dirección .77 está en la segunda"


def bitsPrestados(d):
  for posicion, (titulo, partes) in enumerate((("/24", [("red", 24), ("host", 8)]), ("/27", [("red", 24), ("subred", 3), ("host", 5)]))):
    y = posicion * 74
    d.texto(-14, y + 17, titulo, "end", 14, "nombre")
    limites = d.bits(0, y, pasarABits("192.168.10.0"), partes)
    nombres = ["24 bits de red", "8 de host"] if posicion == 0 else ["24 bits de red", "3 de subred", "5 de host"]
    for (x1, x2), nombre in zip(limites, nombres):
      if nombre == "3 de subred":
        d.senal((x1 + x2) / 2, y + ALTO_BIT, (x1 + x2) / 2 - 14, y + ALTO_BIT + 14)
        d.texto((x1 + x2) / 2 - 4, y + ALTO_BIT + 28, nombre, "end", 13, "numero")
      else:
        d.texto((x1 + x2) / 2, y + ALTO_BIT + 18, nombre, tamano=13)
  return "Para pasar de /24 a /27 se cogen 3 bits de la parte de host y se usan para numerar las subredes"


def ochoSubredes(d):
  for posicion in range(8):
    x = posicion * 82
    clase = "red" if posicion < 5 else "libre"
    d.trozo(x, 0, 82, 48, clase, [".%d" % (posicion * 32), "30 hosts"])
  d.texto(205, 72, "las 5 que se piden", tamano=13)
  d.texto(533, 72, "3 libres", tamano=13)
  return "La red 192.168.10.0/24 dividida en ocho subredes /27: se usan cinco y quedan tres libres"


def vlsm(d):
  escala = 2.6
  trozos = [
    (0, 128, "red", ["Almacén", "192.168.10.0/25"]),
    (128, 64, "subred", ["Oficinas", ".128/26"]),
    (192, 32, "red", ["Tienda", ".192/27"]),
    (224, 4, "subred", []),
    (228, 4, "red", []),
    (232, 24, "libre", ["Libre"]),
  ]
  for inicio, cuantas, clase, renglones in trozos:
    d.trozo(inicio * escala, 0, cuantas * escala, 56, clase, renglones)
  for inicio, x, texto in ((226, 548, "Enlace 1 · .224/30"), (230, 620, "Enlace 2 · .228/30")):
    y = 84 if inicio == 226 else 108
    d.senal(inicio * escala, 56, inicio * escala, y - 5)
    d.senal(inicio * escala, y - 5, inicio * escala - 10, y - 5)
    d.texto(inicio * escala - 14, y, texto, "end", 13)
  return "La red 192.168.10.0/24 repartida con VLSM: una /25, una /26, una /27, dos /30 y 24 direcciones libres"


def topologia(d):
  r1, r2, r3 = d.router(0, 0, "R1"), d.router(250, 0, "R2"), d.router(500, 0, "R3")
  almacen = d.red(0, 96, "Almacén", "192.168.10.0/25")
  oficinas = d.red(250, 96, "Oficinas", "192.168.10.128/26")
  tienda = d.red(500, 96, "Tienda", "192.168.10.192/27")
  d.enlace(r1, r2, (".225", ".226"), "192.168.10.224/30")
  d.enlace(r2, r3, (".229", ".230"), "192.168.10.228/30")
  d.enlace(r1, almacen, (".1", ""))
  d.enlace(r2, oficinas, (".129", ""))
  d.enlace(r3, tienda, (".193", ""))
  return "Tres routers en línea: R1 con la red del almacén, R2 con la de oficinas y R3 con la de la tienda, unidos por dos enlaces /30"


def cuartoRouter(d):
  r3, r4 = d.router(0, 0, "R3"), d.router(250, 0, "R4")
  tienda = d.red(0, 96, "Tienda", "192.168.10.192/27")
  garaje = d.red(250, 96, "Garaje", "192.168.10.240/28")
  d.enlace(r3, r4, (".233", ".234"), "192.168.10.232/30")
  d.enlace(r3, tienda, (".193", ""))
  d.enlace(r4, garaje, (".241", ""))
  return "R3, con la red de la tienda, unido por un enlace /30 a R4, con la red del garaje"


def tresSedes(d):
  internet = d.red(0, -25, "Internet", "203.0.113.0/30", "libre")
  r1 = d.router(250, 0, "R1")
  r2 = d.router(500, 0, "R2")
  r3 = d.router(250, 128, "R3")
  central = d.red(250, -130, "Central", "172.16.20.0/24")
  norte = d.red(690, -25, "Norte", "172.16.21.0/25")
  sur = d.red(440, 103, "Sur", "172.16.21.128/26")
  d.enlace(internet, r1, (".1", ".2"))
  d.enlace(r1, r2, (".193", ".194"), "172.16.21.192/30")
  d.enlace(r2, norte, (".1", ""))
  d.enlace(r3, sur, (".129", ""))
  d.linea(250, -80, 250, -24)
  d.texto(258, -34, ".1", "start", 13, "numero")
  d.enlace(r1, r3, (".197", ".198"), "172.16.21.196/30")
  return "Empresa con tres sedes: R1 en la central une Internet, la sede norte por R2 y la sede sur por R3"


def ipv6(d):
  grupos = ["2001", "0db8", "0000", "0a10", "0000", "0000", "0000", "0025"]
  for posicion, grupo in enumerate(grupos):
    x = posicion * 74
    d.trozo(x, 0, 62, 34, "red" if posicion < 4 else "host")
    d.textos.append('<text class="cifra" x="%g" y="22" text-anchor="middle" font-size="16">%s</text>' % (x + 31, grupo))
    if posicion < 7:
      d.texto(x + 68, 22, ":", clase="nombre")
  d.llave(0, 284, 40, "64 bits de red")
  d.llave(296, 580, 40, "64 bits de host")
  return "Una dirección IPv6 tiene 8 grupos de 4 cifras hexadecimales: los 4 primeros son la red y los 4 últimos, el host"


DIAGRAMAS = {
  "ip-y-mascara": ipYMascara,
  "redes-de-64": rectaDe64,
  "bits-prestados": bitsPrestados,
  "ocho-subredes": ochoSubredes,
  "vlsm": vlsm,
  "tres-routers": topologia,
  "cuarto-router": cuartoRouter,
  "tres-sedes": tresSedes,
  "ipv6": ipv6,
}

dibujarTodos(DIAGRAMAS, Diagrama, DESTINO)
