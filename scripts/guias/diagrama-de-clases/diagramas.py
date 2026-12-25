# Los dibujos de la guía de diagramas de clases.
# Cada función dibuja uno y se guarda en web/portfolio/guia-diagrama-de-clases/img/.
#
# Uso (desde la raíz del repositorio):
#   python scripts/guias/diagrama-de-clases/diagramas.py

from pathlib import Path

from dibujo import Diagrama
from lienzo import dibujarTodos

DESTINO = Path(__file__).resolve().parents[3] / "web" / "portfolio" / "guia-diagrama-de-clases" / "img"


# Dos clases sin atributos y una relación en medio, que es lo que más se repite
def dibujarPareja(d, izquierda, derecha, y=0, separacion=330, **datos):
  a = d.clase(0, y, izquierda)
  b = d.clase(separacion, y, derecha)
  return a, b, d.relacion(a, b, **datos)


def ejemplo(d):
  cliente = d.clase(0, 0, "Cliente", ["- dni: String", "- nombre: String", "- telefono: String"], ["+ contarMascotas(): int"])
  mascota = d.clase(370, 0, "Mascota", ["- nombre: String", "- peso: double"], ["+ pesar(kilos: double): void"])
  d.relacion(cliente, mascota, cuantos=("1", "1..*"), nombre="tiene", en=62)
  perro = d.clase(285, 178, "Perro", ["- numChip: String"])
  ave = d.clase(455, 178, "Ave", ["- numAnilla: String"])
  d.jerarquia(mascota, [perro, ave])
  return "Diagrama de clases: un Cliente tiene una o varias Mascotas, y una Mascota puede ser un Perro o un Ave"


# Las flechas de la tabla de símbolos, con dos cajas pequeñas llamadas A y B
def dibujarFlecha(tipo, navegable="", conClase=False):
  def dibujar(d):
    # Van dentro de una tabla, así que se quedan pequeños
    d.anchoMinimo = 0
    cajas = []
    for x, letra in ((0, "A"), (128, "B")):
      d.piezas.append('<rect class="cabecera" x="%g" y="0" width="30" height="26"/>' % (x - 15))
      d.texto(x, 18, letra, clase="nombre")
      d.ocupar(x - 15, 0, x + 15, 26)
      cajas.append({"x": x, "y": 0, "ancho": 30, "alto": 26, "izquierda": x - 15, "derecha": x + 15, "abajo": 26})
    medio = d.relacion(cajas[0], cajas[1], tipo, navegable=navegable)
    if conClase:
      d.piezas.append('<rect class="cabecera" x="%g" y="44" width="30" height="26"/>' % (medio[0] - 15))
      d.texto(medio[0], 62, "C", clase="nombre")
      d.linea(medio[0], medio[1], medio[0], 44, True)
      d.ocupar(medio[0] - 15, 44, medio[0] + 15, 70)
    return "Símbolo UML: " + dibujar.descripcion
  return dibujar


FLECHAS = {
  "asociacion": ("una línea sin nada es una asociación", "asociacion", "", False),
  "navegable": ("una flecha abierta es una asociación navegable de A a B", "asociacion", "b", False),
  "agregacion": ("un rombo blanco en A es una agregación", "agregacion", "", False),
  "composicion": ("un rombo negro en A es una composición", "composicion", "", False),
  "herencia": ("un triángulo blanco en B dice que A hereda de B", "herencia", "", False),
  "realizacion": ("una línea discontinua con un triángulo blanco dice que A implementa la interfaz B", "realizacion", "", False),
  "asociativa": ("una línea discontinua une la clase asociativa C con la relación", "asociacion", "", True),
}


def partes(d):
  mascota = d.clase(
    0, 0, "Mascota",
    ["- nombre: String", "- peso: double"],
    ["+ pesar(kilos: double): void", "+ getPeso(): double"],
  )
  x = mascota["derecha"]
  d.senal(x, 16, x + 46, 16, ["Nombre", "en singular y con mayúscula"])
  d.senal(x, 58, x + 46, 58, ["Atributos", "lo que guarda cada objeto"])
  d.senal(x, 106, x + 46, 106, ["Métodos", "lo que puede hacer"])
  return "Las tres partes de una clase en UML: arriba el nombre, en medio los atributos y abajo los métodos"


def patinete(d):
  d.clase(
    0, 0, "Patinete",
    ["- codigo: String", "- bateria: int", "- alquilado: boolean"],
    ["+ alquilar(): boolean", "+ devolver(): void", "+ cargar(cantidad: int): void", "+ getBateria(): int"],
  )
  return "Clase Patinete con tres atributos privados y cuatro métodos públicos"


def entrada(d):
  d.clase(
    0, 0, "Entrada",
    ["- pelicula: String", "- fila: int", "# precio: double"],
    ["+ Entrada(pelicula: String, fila: int, precio: double)", "+ aplicarDescuento(porcentaje: double): void", "- estaEnPrimeraFila(): boolean"],
  )
  return "Clase Entrada con dos atributos privados, uno protegido, el constructor, un método público y uno privado"


def asociacion(d):
  dibujarPareja(d, "Cliente", "Mascota", cuantos=("1", "1..*"), nombre="tiene")
  return "Asociación tiene entre Cliente y Mascota: un cliente tiene una o varias mascotas y una mascota es de un solo cliente"


def reflexiva(d):
  mascota = d.clase(0, 0, "Mascota", ["- nombre: String", "- peso: double"])
  d.reflexiva(mascota, "es madre de", ("0..1", "0..*"), ("madre", "crías"), 82)
  return "Asociación reflexiva: una Mascota es madre de ninguna o varias, y tiene una madre o ninguna"


def navegabilidad(d):
  for y, navegable, texto in (
    (0, "b", "El cliente conoce sus mascotas"),
    (74, "a", "La mascota conoce a su dueño"),
    (148, "ab", "Se conocen los dos"),
  ):
    dibujarPareja(d, "Cliente", "Mascota", y, 290, cuantos=("1", "1..*"), navegable=navegable)
    d.texto(360, y + 21, texto, "start", 13)
  return "Navegabilidad: la flecha apunta a la clase a la que se puede llegar desde la otra"


def autobuses(d):
  linea = d.clase(0, 0, "Linea")
  autobus = d.clase(260, 0, "Autobus")
  conductor = d.clase(530, 0, "Conductor")
  d.relacion(linea, autobus, cuantos=("1", "1..*"))
  d.relacion(autobus, conductor, cuantos=("0..1", "1..2"))
  return "Una Linea tiene uno o varios Autobuses, y un Autobus lleva uno o dos Conductores"


def agregacion(d):
  dibujarPareja(d, "Clinica", "Veterinario", tipo="agregacion", cuantos=("0..1", "1..*"))
  return "Agregación: una Clinica tiene uno o varios Veterinarios, con un rombo blanco en Clinica"


def composicion(d):
  dibujarPareja(d, "Factura", "LineaFactura", tipo="composicion", cuantos=("1", "1..*"))
  return "Composición: una Factura tiene una o varias LineaFactura, con un rombo negro en Factura"


def sinHerencia(d):
  d.clase(0, 0, "Perro", ["- nombre: String", "- peso: double", "- numChip: String"], ["+ pesar(kilos: double): void"])
  d.clase(270, 0, "Ave", ["- nombre: String", "- peso: double", "- numAnilla: String"], ["+ pesar(kilos: double): void"])
  return "Las clases Perro y Ave sin herencia: el nombre, el peso y el método pesar están repetidos"


def herencia(d):
  mascota = d.clase(0, 0, "Mascota", ["- nombre: String", "- peso: double"], ["+ pesar(kilos: double): void"])
  perro = d.clase(-100, 170, "Perro", ["- numChip: String"])
  ave = d.clase(100, 170, "Ave", ["- numAnilla: String"])
  d.jerarquia(mascota, [perro, ave])
  return "Herencia: Perro y Ave salen de Mascota, que tiene lo común a las dos"


def interfaz(d):
  facturable = d.clase(0, 0, "Facturable", metodos=["+ getImporte(): double"], interfaz=True)
  consulta = d.clase(-130, 142, "Consulta", ["- fecha: Date", "- motivo: String", "- precio: double"], ["+ getImporte(): double"])
  producto = d.clase(130, 142, "Producto", ["- codigo: String", "- precio: double"], ["+ getImporte(): double"])
  d.jerarquia(facturable, [consulta, producto], "realizacion")
  return "Realización: las clases Consulta y Producto implementan la interfaz Facturable, con línea discontinua"


def eventos(d):
  evento = d.clase(0, 0, "Evento", ["- titulo: String", "- fecha: Date", "- precio: double"], ["+ cancelar(): void"])
  concierto = d.clase(-140, 188, "Concierto", ["- grupo: String", "- telonero: String"], ["+ ponerTelonero(nombre: String): void"])
  obra = d.clase(160, 188, "ObraTeatro", ["- director: String", "- actos: int"])
  d.jerarquia(evento, [concierto, obra])
  return "Herencia: Concierto y ObraTeatro salen de Evento"


def claseAsociativa(d):
  proveedor = d.clase(0, 0, "Proveedor", ["- cif: String", "- nombre: String"])
  producto = d.clase(380, 0, "Producto", ["- codigo: String", "- precio: double"])
  medio = d.relacion(proveedor, producto, cuantos=("1..*", "1..*"), nombre="suministra", en=44)
  suministro = d.clase(medio[0], 122, "Suministro", ["- precioCompra: double", "- diasEntrega: int"])
  d.colgar(suministro, medio)
  return "Clase asociativa: Suministro cuelga de la relación entre Proveedor y Producto y guarda el precio de compra y los días de entrega"


def claseNormal(d):
  veterinario = d.clase(0, 20, "Veterinario", ["- numColegiado: String"])
  consulta = d.clase(285, 10, "Consulta", ["- fecha: Date", "- motivo: String"])
  mascota = d.clase(550, 20, "Mascota", ["- nombre: String"])
  d.relacion(veterinario, consulta, cuantos=("1", "0..*"), en=52)
  d.relacion(consulta, mascota, cuantos=("0..*", "1"), en=52)
  return "Consulta como clase normal entre Veterinario y Mascota: una mascota puede volver a la consulta del mismo veterinario"


def medicamento(d):
  medicamento = d.clase(0, 0, "Medicamento", ["- nombre: String", "- dosis: double"])
  x, y = d.reflexiva(medicamento, "no se puede mezclar con", ("0..*", "0..*"), largo=150)
  incompatibilidad = d.clase(x + 130, y - 34, "Incompatibilidad", ["- efecto: String", "- gravedad: int"])
  d.linea(x, y, incompatibilidad["izquierda"], y, True)
  return "Asociación reflexiva de Medicamento con la clase asociativa Incompatibilidad, que guarda el efecto y la gravedad"


def ternaria(d):
  veterinario = d.clase(0, 62, "Veterinario")
  sala = d.clase(400, 62, "Sala")
  dia = d.clase(200, -40, "Dia")
  rombo = d.ternaria(200, 78)
  turno = d.clase(200, 150, "Turno", ["- horaEntrada: String", "- horaSalida: String"])
  d.relacion(rombo, veterinario, cuantos=("", "0..1"))
  d.relacion(rombo, sala, cuantos=("", "0..1"))
  d.relacion(rombo, dia, cuantos=("", "0..*"))
  d.linea(200, rombo["abajo"], 200, turno["y"], True)
  return "Relación ternaria entre Veterinario, Sala y Dia, con la clase asociativa Turno"


def taller(d):
  cliente = d.clase(0, 0, "Cliente", ["- dni: String", "- nombre: String", "- telefono: String"])
  bicicleta = d.clase(400, 0, "Bicicleta", ["- numBastidor: String", "- marca: String"])
  reparacion = d.clase(400, 190, "Reparacion", ["- numParte: int", "- fecha: Date", "- averia: String"], ["+ calcularCoste(): double"])
  pieza = d.clase(0, 190, "Pieza", ["- codigo: String", "- nombre: String", "- precio: double"])
  d.relacion(cliente, bicicleta, cuantos=("1", "1..*"), nombre="tiene", en=46)
  d.relacion(bicicleta, reparacion, cuantos=("1", "0..*"), nombre="recibe")
  medio = d.relacion(pieza, reparacion, cuantos=("0..*", "0..*"), nombre="se usa en", en=230)
  usada = d.clase(medio[0], 318, "PiezaUsada", ["- cantidad: int"])
  d.colgar(usada, medio)
  return "El taller de bicicletas en un diagrama de clases: Cliente, Bicicleta, Reparacion, Pieza y la clase asociativa PiezaUsada"


def cines(d):
  cine = d.clase(0, 0, "Cine", ["- nombre: String"])
  sala = d.clase(330, 0, "Sala", ["- numero: int", "- aforo: int"])
  proyeccion = d.clase(330, 160, "Proyeccion", ["- fechaHora: Date"])
  pelicula = d.clase(0, 160, "Pelicula", ["- titulo: String"])
  d.relacion(cine, sala, "composicion", cuantos=("1", "1..*"), en=46)
  d.relacion(sala, proyeccion, cuantos=("1", "0..*"))
  d.relacion(pelicula, proyeccion, cuantos=("1", "0..*"), en=206)
  x, y = pelicula["izquierda"], pelicula["abajo"]
  puntos = [(x, y - 26), (x - 78, y - 26), (x - 78, y + 34), (x + 34, y + 34), (x + 34, y)]
  d.codo(puntos)
  d.rotular(puntos[0], puntos[1], "0..1", "anterior", 0)
  d.rotular(puntos[-1], puntos[-2], "0..1", "", 0)
  d.texto(x + 23, y + 19, "secuela", "end", 12, "cursiva")
  return "Cadena de cines en un diagrama de clases: Cine se compone de Sala, Proyeccion une Sala y Pelicula, y una Pelicula puede ser secuela de otra"


def musica(d):
  usuario = d.clase(0, 0, "Usuario", ["- alias: String", "- correo: String"])
  lista = d.clase(390, 0, "ListaReproduccion", ["- nombre: String"], ["+ calcularDuracion(): int"])
  cancion = d.clase(390, 190, "Cancion", ["- titulo: String", "- segundos: int"], ["+ getMinutos(): double"])
  artista = d.clase(0, 190, "Artista", ["- nombre: String", "- pais: String"])
  d.relacion(usuario, lista, "composicion", cuantos=("1", "0..*"), nombre="crea", en=50)
  d.relacion(lista, cancion, "agregacion", cuantos=("0..*", "0..*"))
  d.relacion(artista, cancion, cuantos=("1..*", "1..*"), nombre="canta", en=242)
  return "Aplicación de música: Usuario se compone de ListaReproduccion, que agrupa Canciones, y cada Cancion es de uno o varios Artistas"


def biblioteca(d):
  autor = d.clase(0, 0, "Autor", ["- nombre: String", "- pais: String"])
  libro = d.clase(400, 0, "Libro", ["- isbn: String", "- titulo: String"])
  ejemplar = d.clase(400, 172, "Ejemplar", ["- codigo: String", "- estado: String"], ["+ estaPrestado(): boolean"])
  prestamo = d.clase(
    0, 172, "Prestamo",
    ["- fechaPrestamo: Date", "- fechaDevolucion: Date"],
    ["+ devolver(fecha: Date): void", "+ calcularRetraso(): int"],
  )
  socio = d.clase(0, 382, "Socio", ["- numero: int", "- nombre: String"])
  d.relacion(autor, libro, cuantos=("1..*", "1..*"), nombre="escribe", en=48)
  d.relacion(libro, ejemplar, "composicion", cuantos=("1", "1..*"))
  d.relacion(prestamo, ejemplar, cuantos=("0..*", "1"), en=226)
  d.relacion(prestamo, socio, cuantos=("0..*", "1"))
  return "Biblioteca: Autor escribe Libro, Libro se compone de Ejemplar, y Prestamo une Ejemplar y Socio"


def hotel(d):
  hotel = d.clase(0, 0, "Hotel", ["- nombre: String", "- estrellas: int"])
  habitacion = d.clase(400, 0, "Habitacion", ["- numero: int", "- tipo: String", "- precioNoche: double"])
  servicio = d.clase(0, 210, "Servicio", ["- nombre: String", "- precio: double"])
  reserva = d.clase(400, 190, "Reserva", ["- fechaEntrada: Date", "- noches: int"], ["+ calcularTotal(): double"])
  cliente = d.clase(400, 372, "Cliente", ["- dni: String", "- nombre: String"])
  d.relacion(hotel, habitacion, "composicion", cuantos=("1", "1..*"), en=46)
  d.relacion(hotel, servicio, cuantos=("1", "0..*"), nombre="ofrece")
  d.relacion(reserva, habitacion, cuantos=("0..*", "1..*"))
  d.relacion(reserva, cliente, cuantos=("1..*", "1"))
  medio = d.relacion(servicio, reserva, cuantos=("0..*", "0..*"), nombre="se usa en", en=244)
  uso = d.clase(medio[0], 330, "Uso", ["- veces: int"])
  d.colgar(uso, medio)
  return "Hotel: Hotel se compone de Habitacion y ofrece Servicio; Reserva une Cliente y Habitacion, y la clase asociativa Uso cuenta los servicios de cada reserva"


def mensajeria(d):
  localizable = d.clase(220, 0, "Localizable", metodos=["+ obtenerPosicion(): String"], interfaz=True)
  envio = d.clase(0, 150, "Envio", ["- codigo: String", "- peso: double"], ["+ cargarEn(furgoneta: Furgoneta): void", "+ calcularPrecio(): double", "+ obtenerPosicion(): String"])
  furgoneta = d.clase(440, 150, "Furgoneta", ["- matricula: String", "- posicion: String"], ["+ moverA(posicion: String): void", "+ obtenerPosicion(): String"])
  d.jerarquia(localizable, [envio, furgoneta], "realizacion")
  d.relacion(furgoneta, envio, "agregacion", cuantos=("0..1", "0..*"), en=206)
  urgente = d.clase(-112, 360, "EnvioUrgente", ["- horaLimite: int"], ["+ calcularPrecio(): double"])
  fragil = d.clase(112, 360, "EnvioFragil", ["- valorSeguro: double"], ["+ calcularPrecio(): double"])
  d.jerarquia(envio, [urgente, fragil])
  return "Mensajería: Envio y Furgoneta implementan Localizable, una Furgoneta lleva Envios, y EnvioUrgente y EnvioFragil heredan de Envio"


def liga(d):
  equipo = d.clase(0, 0, "Equipo", ["- nombre: String", "- ciudad: String"], ["+ contarVictorias(): int"])
  partido = d.clase(430, 0, "Partido", ["- fecha: Date", "- puntosLocal: int", "- puntosVisitante: int"])
  jugador = d.clase(0, 196, "Jugador", ["- dorsal: int", "- nombre: String"])
  d.relacion(equipo, partido, cuantos=("1", "0..*"), papeles=("local", ""), nombre="juega en casa", en=34)
  d.relacion(equipo, partido, cuantos=("1", "0..*"), papeles=("visitante", ""), nombre="juega fuera", en=88)
  d.relacion(equipo, jugador, "agregacion", cuantos=("0..1", "5..15"))
  medio = d.relacion(jugador, partido, cuantos=("0..*", "0..*"), nombre="participa en", puntos=[(jugador["derecha"], 232), (430, 232), (430, partido["abajo"])])
  actuacion = d.clase(medio[0], 280, "Actuacion", ["- puntos: int", "- faltas: int"])
  d.colgar(actuacion, medio)
  return "Liga de baloncesto: Equipo y Partido tienen dos relaciones, local y visitante; Equipo agrupa Jugadores y la clase asociativa Actuacion guarda sus puntos en cada Partido"


def clinica(d):
  clinica = d.clase(0, 0, "Clinica", ["- nombre: String"])
  veterinario = d.clase(320, 0, "Veterinario", ["- numColegiado: String", "- nombre: String"])
  consulta = d.clase(640, 0, "Consulta", ["- fecha: Date", "- motivo: String", "- precio: double"], ["+ getImporte(): double"])
  cliente = d.clase(0, 178, "Cliente", ["- dni: String", "- nombre: String", "- telefono: String"], ["+ contarMascotas(): int"])
  mascota = d.clase(320, 178, "Mascota", ["- nombre: String", "- peso: double"], ["+ pesar(kilos: double): void"])
  perro = d.clase(242, 348, "Perro", ["- numChip: String"])
  ave = d.clase(402, 348, "Ave", ["- numAnilla: String"])
  facturable = d.clase(660, 330, "Facturable", metodos=["+ getImporte(): double"], interfaz=True)
  factura = d.clase(0, 486, "Factura", ["- numero: int", "- fecha: Date"], ["+ calcularTotal(): double"])
  linea = d.clase(320, 486, "LineaFactura", ["- cantidad: int"], ["+ calcularImporte(): double"])
  proveedor = d.clase(0, 664, "Proveedor", ["- cif: String", "- nombre: String"])
  producto = d.clase(660, 640, "Producto", ["- codigo: String", "- precio: double"], ["+ getImporte(): double"])
  d.relacion(clinica, veterinario, "agregacion", cuantos=("0..1", "1..*"), en=36)
  d.relacion(veterinario, consulta, cuantos=("1", "0..*"), nombre="pasa", en=36)
  d.relacion(cliente, mascota, cuantos=("1", "1..*"), nombre="tiene", en=226)
  d.relacion(mascota, consulta, cuantos=("1", "0..*"), nombre="va a", puntos=[(mascota["derecha"], 226), (590, 226), (590, consulta["abajo"])], tramo=0)
  d.jerarquia(mascota, [perro, ave])
  d.relacion(cliente, factura, cuantos=("1", "0..*"), nombre="recibe")
  d.relacion(factura, linea, "composicion", cuantos=("1", "1..*"), en=530)
  d.relacion(linea, facturable, cuantos=("0..*", "1"), nombre="cobra", puntos=[(linea["derecha"], 530), (600, 530), (600, facturable["abajo"])], tramo=0)
  d.relacion(consulta, facturable, "realizacion", en=690)
  d.relacion(producto, facturable, "realizacion", en=690)
  medio = d.relacion(proveedor, producto, cuantos=("1..*", "1..*"), nombre="suministra", en=706)
  suministro = d.clase(medio[0], 760, "Suministro", ["- precioCompra: double", "- diasEntrega: int"])
  d.colgar(suministro, medio)
  return "Diagrama de clases completo de una clínica veterinaria, con trece clases y una interfaz"


DIAGRAMAS = {
  "ejemplo": ejemplo,
  "partes-de-una-clase": partes,
  "ejercicio-patinete": patinete,
  "ejercicio-entrada": entrada,
  "asociacion": asociacion,
  "reflexiva": reflexiva,
  "navegabilidad": navegabilidad,
  "ejercicio-autobuses": autobuses,
  "agregacion": agregacion,
  "composicion": composicion,
  "sin-herencia": sinHerencia,
  "herencia": herencia,
  "interfaz": interfaz,
  "ejercicio-eventos": eventos,
  "clase-asociativa": claseAsociativa,
  "clase-normal": claseNormal,
  "reflexiva-asociativa": medicamento,
  "ternaria": ternaria,
  "taller": taller,
  "ejercicio-cines": cines,
  "ejercicio-musica": musica,
  "ejercicio-biblioteca": biblioteca,
  "ejercicio-hotel": hotel,
  "ejercicio-mensajeria": mensajeria,
  "ejercicio-liga": liga,
  "ejercicio-clinica": clinica,
}

for nombre, (descripcion, tipo, navegable, conClase) in FLECHAS.items():
  dibujar = dibujarFlecha(tipo, navegable, conClase)
  dibujar.descripcion = descripcion
  DIAGRAMAS["flecha-" + nombre] = dibujar

dibujarTodos(DIAGRAMAS, Diagrama, DESTINO)
