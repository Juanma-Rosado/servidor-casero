# Las piezas de los dibujos de planificación:
#  - secuencia: la cuadrícula de un ejercicio, con una fila por proceso y otra para la CPU.
#  - tiras: solo la fila de la CPU de varios algoritmos, una debajo de otra.
#  - estado, recurso y flecha: los estados de un proceso y los interbloqueos.
#
# Las medidas van en píxeles.

import sys
from pathlib import Path

# lienzo.py está en la carpeta de arriba
sys.path.append(str(Path(__file__).resolve().parents[1]))
from lienzo import ACENTO, PAPEL, TINTA, Lienzo

CASILLA = 25
ALTO_FILA = 25
ANCHO_NOMBRE = 46

# El color de cada proceso en las tiras: la clase de la casilla y la de su letra
COLORES = {
  "A": ("cpu", "claro"),
  "B": ("espera", "nombre"),
  "C": ("oscuro", "claro"),
  "D": ("suaveBorde", "nombre"),
}

# Lo que ocupa cada letra de Verdana, en partes de su tamaño
ESTRECHAS = "fijltrI.,:;/()-' "


class Diagrama(Lienzo):
  anchoMinimo = 460
  estilos = (
    "  .fondo { stroke: #d8cfbf; stroke-width: 1; }\n"
    "  .espera { fill: #efe0c9; stroke: #d8cfbf; stroke-width: 1; }\n"
    "  .cpu { fill: %s; stroke: %s; stroke-width: 1; }\n"
    "  .suave { fill: #efe6d8; }\n"
    "  .resalta { fill: #e9bfb0; }\n"
    "  .suaveBorde { fill: #e9bfb0; stroke: #d8cfbf; stroke-width: 1; }\n"
    "  .nombre { font-weight: bold; }\n"
    "  .claro { fill: %s; font-weight: bold; }\n"
    "  .cifra { fill: #5c564d; }\n"
    "  .oscuro { fill: #5c564d; stroke: #d8cfbf; stroke-width: 1; }\n"
    % (ACENTO, PAPEL, PAPEL)
  )

  def medir(self, texto, tamano):
    return sum(0.42 if letra in ESTRECHAS else 0.66 for letra in texto) * tamano

  def casilla(self, x, y, clase, letra="", claseLetra="nombre"):
    self.piezas.append(
      '<rect class="%s" x="%g" y="%g" width="%d" height="%d"/>' % (clase, x, y, CASILLA, ALTO_FILA)
    )
    if letra:
      self.texto(x + CASILLA / 2, y + 17, letra, tamano=13, clase=claseLetra)
    self.ocupar(x, y, x + CASILLA, y + ALTO_FILA)

  # Los números van en las líneas y no en las casillas: así el fin se lee sin sumar 1
  def reglaDeTiempo(self, x, y, ciclos):
    for instante in range(ciclos + 1):
      self.texto(x + instante * CASILLA, y, str(instante), tamano=11, clase="cifra")

  # La cuadrícula entera. secuencia es la lista con quién está en la CPU en cada ciclo
  def secuencia(self, procesos, secuencia, leyenda=True):
    ciclos = len(secuencia)
    self.reglaDeTiempo(0, -6, ciclos)
    for fila, proceso in enumerate(procesos):
      y = fila * ALTO_FILA
      fin = ciclos - secuencia[::-1].index(proceso.nombre)
      self.texto(-14, y + 17, proceso.nombre, ancla="end", clase="nombre")
      for ciclo, enCpu in enumerate(secuencia):
        if enCpu == proceso.nombre:
          clase = "cpu"
        elif proceso.llegada <= ciclo < fin:
          clase = "espera"
        else:
          clase = "fondo"
        self.casilla(ciclo * CASILLA, y, clase)
    y = len(procesos) * ALTO_FILA + 12
    self.texto(-14, y + 17, "CPU", ancla="end", tamano=13, clase="nombre")
    for ciclo, enCpu in enumerate(secuencia):
      self.casilla(ciclo * CASILLA, y, "fondo", enCpu or "")
    if leyenda:
      self.leyenda(0, y + ALTO_FILA + 18)
    self.ocupar(-ANCHO_NOMBRE, 0, 0, 0)

  # Las secuencias de varios algoritmos. filas es una lista de (nombre, secuencia)
  def tiras(self, filas):
    self.reglaDeTiempo(0, -6, max(len(secuencia) for _, secuencia in filas))
    for posicion, (nombre, secuencia) in enumerate(filas):
      y = posicion * (ALTO_FILA + 10)
      self.texto(-14, y + 17, nombre, ancla="end", tamano=13)
      for ciclo, enCpu in enumerate(secuencia):
        clase, claseLetra = COLORES[enCpu]
        self.casilla(ciclo * CASILLA, y, clase, enCpu, claseLetra)

  def leyenda(self, x, y):
    for clase, explicacion in (("cpu", "en la CPU"), ("espera", "esperando")):
      self.piezas.append('<rect class="%s" x="%g" y="%g" width="14" height="14"/>' % (clase, x, y))
      self.texto(x + 21, y + 12, explicacion, ancla="start", tamano=12)
      x += 118
    self.ocupar(x, y, x, y + 14)

  # Un estado de un proceso o un proceso de un interbloqueo
  def estado(self, x, y, nombre, ancho=124, clase="suave"):
    self.piezas.append(
      '<rect class="%s" x="%g" y="%g" width="%g" height="44" rx="22"/>' % (clase, x - ancho / 2, y - 22, ancho)
    )
    self.texto(x, y + 5, nombre, clase="nombre")
    self.ocupar(x - ancho / 2, y - 22, x + ancho / 2, y + 22)

  # Un recurso: la impresora, un fichero...
  def recurso(self, x, y, nombre, ancho=112):
    self.piezas.append(
      '<rect class="resalta" x="%g" y="%g" width="%g" height="40"/>' % (x - ancho / 2, y - 20, ancho)
    )
    self.texto(x, y + 5, nombre, tamano=13)
    self.ocupar(x - ancho / 2, y - 20, x + ancho / 2, y + 20)

  # Una flecha recta entre dos puntos. La punta va en el segundo
  def flecha(self, x1, y1, x2, y2, discontinua=False):
    largo = ((x2 - x1) ** 2 + (y2 - y1) ** 2) ** 0.5
    ux, uy = (x2 - x1) / largo, (y2 - y1) / largo
    baseX, baseY = x2 - ux * 10, y2 - uy * 10
    self.linea(x1, y1, baseX, baseY, discontinua)
    self.piezas.append(
      '<polygon class="lleno" points="%g,%g %g,%g %g,%g"/>'
      % (x2, y2, baseX - uy * 4.5, baseY + ux * 4.5, baseX + uy * 4.5, baseY - ux * 4.5)
    )
