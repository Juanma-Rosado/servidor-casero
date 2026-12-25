# Dibuja los diagramas de la guía de planificación de procesos.
#
# Las secuencias no están escritas a mano: las calcula planificador.py.
#
# Uso (desde la raíz del repositorio):
#   python scripts/guias/planificacion-de-procesos/diagramas.py

from dibujo import Diagrama
from lienzo import dibujarTodos
from pathlib import Path
from planificador import Proceso, planificar

DESTINO = Path(__file__).resolve().parents[3] / "web" / "portfolio" / "guia-planificacion-de-procesos" / "img"

# Los cuatro procesos de toda la guía: llegada, ciclos y prioridad
CUATRO = "0,5,3;1,3,1;4,6,2;5,2,1"


# "0,5,3;1,3,1" → los procesos A y B
def leerProcesos(datos):
  return [
    Proceso("ABCDEFGH"[posicion], *map(int, proceso.split(",")))
    for posicion, proceso in enumerate(datos.split(";"))
  ]


# "AABBB" → "A del 0 al 2, B del 2 al 5"
def contarTramos(secuencia):
  tramos = []
  for instante, nombre in enumerate(secuencia):
    if tramos and tramos[-1][0] == nombre:
      tramos[-1][2] = instante + 1
    else:
      tramos.append([nombre, instante, instante + 1])
  return ", ".join("%s del %d al %d" % (nombre or "parada", inicio, fin) for nombre, inicio, fin in tramos)


# Crea la función que dibuja una secuencia, que es lo que pide dibujarTodos
def crearSecuencia(datos, algoritmo, **opciones):
  def dibujar(diagrama):
    procesos = leerProcesos(datos)
    secuencia = planificar(procesos, algoritmo, **opciones).secuencia
    diagrama.secuencia(procesos, secuencia)
    return "Secuencia en la CPU: " + contarTramos(secuencia)

  return dibujar


def estados(d):
  d.estado(110, 60, "Preparado")
  d.estado(430, 60, "En ejecución", 140, "resalta")
  d.estado(270, 190, "Bloqueado")
  d.flecha(174, 50, 358, 50)
  d.texto(266, 40, "despacho", tamano=13)
  d.flecha(358, 71, 174, 71)
  d.texto(266, 90, "tiempo excedido", tamano=13)
  d.flecha(410, 84, 312, 167)
  d.texto(374, 138, "bloqueo", ancla="start", tamano=13)
  d.flecha(228, 167, 130, 84)
  d.texto(166, 138, "despertar", ancla="end", tamano=13)
  return "Los tres estados de un proceso y los cuatro cambios: despacho, tiempo excedido, bloqueo y despertar"


# Los cuatro algoritmos con los mismos procesos
def comparacion(d):
  procesos = leerProcesos(CUATRO)
  filas = [
    ("FIFO", planificar(procesos, "fifo").secuencia),
    ("Round Robin", planificar(procesos, "rr", quantum=2).secuencia),
    ("Prioridades", planificar(procesos, "prioridades").secuencia),
    ("SRT", planificar(procesos, "srt").secuencia),
  ]
  d.tiras(filas)
  return "Los mismos procesos con cuatro algoritmos. " + ". ".join(
    nombre + ": " + contarTramos(secuencia) for nombre, secuencia in filas
  )


def interbloqueo(d):
  d.estado(90, 130, "Proceso A", 116)
  d.estado(450, 130, "Proceso B", 116)
  d.recurso(270, 40, "Impresora")
  d.recurso(270, 220, "Escáner")
  d.flecha(212, 50, 122, 105)
  d.texto(150, 66, "la tiene A", ancla="end", tamano=13)
  d.flecha(420, 105, 330, 50, True)
  d.texto(390, 66, "la espera B", ancla="start", tamano=13)
  d.flecha(330, 210, 420, 155)
  d.texto(390, 200, "lo tiene B", ancla="start", tamano=13)
  d.flecha(122, 155, 212, 210, True)
  d.texto(150, 200, "lo espera A", ancla="end", tamano=13)
  return "Interbloqueo: A tiene la impresora y espera el escáner, y B tiene el escáner y espera la impresora"


DIAGRAMAS = {
  "estados": estados,
  "fifo": crearSecuencia(CUATRO, "fifo"),
  "round-robin": crearSecuencia(CUATRO, "rr", quantum=2),
  "round-robin-1": crearSecuencia(CUATRO, "rr", quantum=1),
  "prioridades": crearSecuencia(CUATRO, "prioridades"),
  "prioridades-sin-quitar": crearSecuencia(CUATRO, "prioridades", apropiativo=False),
  "srt": crearSecuencia(CUATRO, "srt"),
  "comparacion": comparacion,
  "interbloqueo": interbloqueo,
  # Las soluciones de los ejercicios
  "ej-hueco": crearSecuencia("0,3,1;2,2,1;7,4,1;8,1,1", "fifo"),
  "ej-empate": crearSecuencia("0,4,1;2,7,1;3,3,1", "rr", quantum=3),
  "ej-cuatro-prioridades": crearSecuencia("0,4,2;1,5,3;2,2,1;8,3,2", "prioridades"),
  "ej-srt-empate": crearSecuencia("0,6,1;2,4,1;3,1,1;8,2,1", "srt"),
  "ej-cinco-fifo": crearSecuencia("0,4,1;1,7,1;3,2,1;6,3,1;9,1,1", "fifo"),
  "ej-quantum-2": crearSecuencia("0,6,1;1,4,1;3,5,1", "rr", quantum=2),
  "ej-quantum-4": crearSecuencia("0,6,1;1,4,1;3,5,1", "rr", quantum=4),
  "ej-quitando": crearSecuencia("0,6,3;2,4,1;3,3,2;5,2,1", "prioridades"),
  "ej-sin-quitar": crearSecuencia("0,6,3;2,4,1;3,3,2;5,2,1", "prioridades", apropiativo=False),
  "ej-cinco-srt": crearSecuencia("0,7,1;2,4,1;3,1,1;5,2,1;12,3,1", "srt"),
  "ej-examen-prioridades": crearSecuencia("0,4,2;1,5,3;2,3,1;3,4,2", "prioridades"),
  "ej-examen-round-robin": crearSecuencia("0,4,2;1,5,3;2,3,1;3,4,2", "rr", quantum=1),
  "ej-fallo": crearSecuencia("0,3,1;1,5,1;4,2,1", "rr", quantum=2),
}

if __name__ == "__main__":
  dibujarTodos(DIAGRAMAS, Diagrama, DESTINO)
