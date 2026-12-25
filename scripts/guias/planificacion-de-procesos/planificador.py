# Los algoritmos de planificación de la guía, ciclo a ciclo, como se hacen en papel.
# Con esto se dibujan las secuencias de diagramas.py y se comprueban las tablas.
#
# Los empates se resuelven siempre igual:
#  - Round Robin: primero el que ya esperaba, luego el que llega y el último el que sale de la CPU.
#  - En los demás, el que llegó antes. Si llegaron a la vez, el que va antes en la lista.

from collections import namedtuple

# La prioridad 1 es la más alta
Proceso = namedtuple("Proceso", "nombre llegada ciclos prioridad", defaults=[1])
Resultado = namedtuple("Resultado", "secuencia pasos estadisticas")


# De los que esperan, el que tiene que entrar en la CPU
def elegirSiguiente(cola, algoritmo, quedan):
  if algoritmo == "prioridades":
    return min(cola, key=lambda proceso: (proceso.prioridad, proceso.llegada, proceso.nombre))
  if algoritmo == "srt":
    return min(cola, key=lambda proceso: (quedan[proceso.nombre], proceso.llegada, proceso.nombre))
  return cola[0]


# Dice si el que está en la CPU la tiene que soltar sin haber terminado
def tieneQueSalir(actual, cola, algoritmo, quedan, seguidos, quantum, apropiativo):
  if algoritmo == "rr":
    return seguidos == quantum
  if algoritmo == "fifo" or not apropiativo:
    return False
  if algoritmo == "prioridades":
    return any(otro.prioridad < actual.prioridad for otro in cola)
  return any(quedan[otro.nombre] < quedan[actual.nombre] for otro in cola)


def calcularEstadisticas(procesos, secuencia):
  filas = []
  for proceso in procesos:
    fin = len(secuencia) - secuencia[::-1].index(proceso.nombre)
    retorno = fin - proceso.llegada
    filas.append((proceso, fin, retorno, retorno - proceso.ciclos))
  return filas


# Devuelve quién está en la CPU en cada ciclo (None si está parada),
# los cambios con la cola que queda en cada uno, y las estadísticas
def planificar(procesos, algoritmo, quantum=1, apropiativo=True, primeroElQueSale=False):
  quedan = {proceso.nombre: proceso.ciclos for proceso in procesos}
  cola, secuencia, pasos = [], [], []
  actual, seguidos = None, 0

  while any(quedan.values()):
    instante = len(secuencia)
    llegan = [proceso for proceso in procesos if proceso.llegada == instante]
    terminado = actual if actual and quedan[actual.nombre] == 0 else None
    sale = None

    if terminado:
      actual = None
    elif actual and tieneQueSalir(actual, cola + llegan, algoritmo, quedan, seguidos, quantum, apropiativo):
      sale, actual = actual, None
    if sale and primeroElQueSale:
      cola += [sale] + llegan
    else:
      cola += llegan + ([sale] if sale else [])

    entra = None
    if actual is None and cola:
      actual = entra = elegirSiguiente(cola, algoritmo, quedan)
      cola.remove(actual)
      seguidos = 0
    if llegan or terminado or sale or entra:
      pasos.append((instante, llegan, terminado, sale, entra, list(cola)))

    secuencia.append(actual.nombre if actual else None)
    if actual:
      quedan[actual.nombre] -= 1
      seguidos += 1
  return Resultado(secuencia, pasos, calcularEstadisticas(procesos, secuencia))
