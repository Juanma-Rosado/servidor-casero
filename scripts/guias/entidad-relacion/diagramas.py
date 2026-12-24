# Los diagramas de la guía del modelo entidad-relación.
# Cada función dibuja uno y se guarda en web/portfolio/guia-entidad-relacion/img/.
#
# Uso (desde la raíz del repositorio):
#   python scripts/guias/entidad-relacion/diagramas.py

from pathlib import Path

from dibujo import Diagrama

DESTINO = Path(__file__).resolve().parents[3] / "web" / "portfolio" / "guia-entidad-relacion" / "img"


# Dos entidades y una relación en medio, que es lo que más se repite
def dibujarBinaria(d, izquierda, nombre, derecha, participaciones, cardinalidad, debil=False, letra=""):
  a = d.entidad(80, 100, izquierda)
  r = d.relacion(300, 100, nombre, letra)
  b = d.entidad(520, 100, derecha, debil)
  d.unir(r, a, participaciones[0], flecha=cardinalidad[0] in "NM")
  d.unir(r, b, participaciones[1], flecha=cardinalidad[-1] in "NM")
  d.texto(300, 100 - r["alto"] / 2 - 9, cardinalidad, tamano=13, clase="numero")
  return a, r, b


def ejemplo(d):
  cliente, tiene, bicicleta = dibujarBinaria(d, "CLIENTE", "Tiene", "BICICLETA", ("(1,1)", "(1,N)"), "1:N")
  d.atributo(cliente, "arriba", "dni", "clave", -30)
  d.atributo(cliente, "arriba", "nombre", sitio=28)
  d.atributo(cliente, "abajo", "teléfono", "opcional")
  d.atributo(bicicleta, "arriba", "num_bastidor", "clave", -34)
  d.atributo(bicicleta, "arriba", "marca", sitio=36)
  d.atributo(bicicleta, "abajo", "color")
  return "Diagrama entidad-relación: un CLIENTE tiene una o varias BICICLETAS y cada BICICLETA es de un solo CLIENTE"


def simbolos(d):
  filas = [
    ("clave", "Clave principal (identificador)"),
    ("alternativa", "Clave alternativa"),
    ("normal", "Atributo obligatorio"),
    ("opcional", "Atributo opcional"),
    ("multivaluado", "Atributo multivaluado"),
    ("derivado", "Atributo derivado"),
  ]
  d.entidad(80, 40, "ENTIDAD")
  d.texto(165, 45, "Entidad fuerte", "start", 13)
  d.entidad(80, 106, "ENTIDAD", debil=True)
  d.texto(165, 111, "Entidad débil", "start", 13)
  d.relacion(80, 180, "Relación")
  d.texto(165, 185, "Relación entre entidades", "start", 13)
  for posicion, (tipo, nombre) in enumerate(filas):
    y = 30 + posicion * 32
    borde = {"x": 420, "y": y, "ancho": 0, "alto": 0}
    d.atributo(borde, "derecha", nombre, tipo, largo=42)
  return "Símbolos de la notación de Chen que se usan en la guía: entidad fuerte, entidad débil, relación y los seis tipos de atributo"


def atributos(d):
  alumno = d.entidad(300, 130, "ALUMNO")
  d.atributo(alumno, "izquierda", "num_expediente", "clave", -12, 60)
  d.atributo(alumno, "izquierda", "dni", "alternativa", 12, 60)
  d.atributo(alumno, "arriba", "nombre", sitio=-34, largo=34)
  d.atributo(alumno, "arriba", "teléfono", "opcional", 34, 34)
  d.atributo(alumno, "derecha", "correos", "multivaluado", -12, 60)
  d.atributo(alumno, "derecha", "edad", "derivado", 12, 60)
  d.atributo(alumno, "abajo", "fecha_nacimiento", sitio=-34, largo=78)
  direccion = d.atributo(alumno, "abajo", "", sitio=34, largo=34)
  d.texto(direccion["x"] - 12, direccion["y"] + 5, "dirección", "end", 12)
  for sitio, nombre in ((-14, "calle"), (4, "número"), (22, "cp")):
    d.linea(direccion["x"] + 6, direccion["y"], 420, direccion["y"] + sitio)
    d.circulo(420, direccion["y"] + sitio)
    d.texto(431, direccion["y"] + sitio + 4, nombre, "start", 12)
  return "Entidad ALUMNO con un atributo de cada tipo: clave, alternativa, obligatorio, opcional, multivaluado, derivado y compuesto"


def participacion(d):
  dibujarBinaria(d, "TÉCNICO", "Repara", "EQUIPO", ("(1,N)", "(0,N)"), "N:M")
  return "Relación Repara entre TÉCNICO y EQUIPO con sus participaciones: (1,N) junto a TÉCNICO y (0,N) junto a EQUIPO"


def unoAUno(d):
  dibujarBinaria(d, "PROFESOR", "Es tutor de", "GRUPO", ("(1,1)", "(0,1)"), "1:1")
  return "Relación 1:1: un PROFESOR es tutor de un GRUPO como mucho, y cada GRUPO tiene un tutor"


def unoAMuchos(d):
  dibujarBinaria(d, "GRUPO", "Tiene", "ALUMNO", ("(1,1)", "(1,N)"), "1:N")
  return "Relación 1:N: un GRUPO tiene varios ALUMNOS y cada ALUMNO está en un solo GRUPO"


def muchosAMuchos(d):
  _, cursa, _ = dibujarBinaria(d, "ALUMNO", "Cursa", "MÓDULO", ("(0,N)", "(1,N)"), "N:M")
  d.atributo(cursa, "abajo", "nota", "opcional")
  return "Relación N:M: un ALUMNO cursa varios MÓDULOS y en un MÓDULO hay varios ALUMNOS. La nota es un atributo de la relación"


# Una entidad que se relaciona con ella misma
def dibujarReflexiva(d, x, y, entidad, nombre, izquierda, derecha, cardinalidad):
  e = d.entidad(x, y, entidad)
  r = d.relacion(x, y - 112, nombre)
  for signo, participacion, ancla in ((-1, izquierda, "end"), (1, derecha, "start")):
    borde = x + signo * (max(e["ancho"], r["ancho"]) / 2 + 34)
    d.codo([(x + signo * r["ancho"] / 2, y - 112), (borde, y - 112), (borde, y - 10), (x + signo * e["ancho"] / 2, y - 10)])
    d.texto(borde + signo * 8, y - 44, participacion, ancla, 13, "numero")
  d.texto(x, y - 112 - r["alto"] / 2 - 9, cardinalidad, tamano=13, clase="numero")
  return e, r


def reflexiva(d):
  dibujarReflexiva(d, 160, 200, "EMPLEADO", "Es jefe de", "(0,1)", "(0,N)", "1:N")
  dibujarReflexiva(d, 520, 200, "MÓDULO", "Es requisito\nde", "(0,N)", "(0,N)", "N:M")
  return "Dos relaciones reflexivas: EMPLEADO es jefe de EMPLEADO, 1:N, y MÓDULO es requisito de MÓDULO, N:M"


# Une una relación con una entidad que ya tiene una reflexiva, sin pisar su línea
def unirPorDebajo(d, relacion, entidad, participacion):
  y = relacion["y"]
  x1 = relacion["x"] - relacion["ancho"] / 2
  x2 = entidad["x"] + entidad["ancho"] / 2
  d.linea(x1, y, x2, y)
  d.punta(x1, y, x2, y)
  d.texto(x1 - 6, y + 18, participacion, "end", 13, "numero")


# Tres entidades alrededor de una relación
def dibujarTernaria(d, nombres, relacion, participaciones, cardinalidad):
  r = d.relacion(330, 90, relacion)
  piezas = [d.entidad(90, 90, nombres[0]), d.entidad(570, 90, nombres[1]), d.entidad(330, 220, nombres[2])]
  for pieza, participacion in zip(piezas, participaciones):
    d.unir(r, pieza, participacion)
  d.texto(330, 90 - r["alto"] / 2 - 9, cardinalidad, tamano=13, clase="numero")
  return piezas, r


def ternaria(d):
  dibujarTernaria(d, ("GRUPO", "DÍA", "ESCENARIO"), "Toca", ("(0,N)", "(0,N)", "(0,1)"), "N:M:1")
  return "Relación ternaria Toca entre GRUPO, DÍA y ESCENARIO, con cardinalidad N:M:1"


def tresBinarias(d):
  grupo = d.entidad(90, 60, "GRUPO")
  dia = d.entidad(570, 60, "DÍA")
  escenario = d.entidad(330, 230, "ESCENARIO")
  r1 = d.relacion(330, 60, "Actúa el")
  r2 = d.relacion(90, 230, "Pisa")
  r3 = d.relacion(570, 230, "Abre el")
  for relacion, primera, segunda in ((r1, grupo, dia), (r2, grupo, escenario), (r3, dia, escenario)):
    d.unir(relacion, primera)
    d.unir(relacion, segunda)
  return "GRUPO, DÍA y ESCENARIO unidos de dos en dos con tres relaciones binarias"


def debilExistencia(d):
  socio, _, invitado = dibujarBinaria(d, "SOCIO", "Invita a", "INVITADO", ("(1,1)", "(0,N)"), "1:N", True, "E")
  d.atributo(socio, "abajo", "num_socio", "clave")
  d.atributo(invitado, "abajo", "dni", "clave", -26)
  d.atributo(invitado, "abajo", "nombre", sitio=28)
  return "Entidad débil por existencia: INVITADO tiene su propia clave, el dni, pero depende de un SOCIO"


def debilIdentificacion(d):
  cine, _, sala = dibujarBinaria(d, "CINE", "Tiene", "SALA", ("(1,1)", "(1,N)"), "1:N", True, "ID")
  d.atributo(cine, "abajo", "cod_cine", "clave")
  d.atributo(sala, "abajo", "num_sala", "parcial", -34)
  d.atributo(sala, "abajo", "aforo", sitio=34)
  return "Entidad débil por identificación: SALA necesita el código de su CINE, porque num_sala se repite en todos"


# Un supertipo con dos subtipos
def dibujarJerarquia(d, x, y, supertipo, subtipos, exclusiva, total, pie=""):
  arriba = d.entidad(x, y, supertipo)
  abajo = [d.entidad(x - 74, y + 165, subtipos[0]), d.entidad(x + 74, y + 165, subtipos[1])]
  d.jerarquia(arriba, abajo, exclusiva, total)
  if pie:
    d.texto(x, y + 212, pie, tamano=13, clase="numero")
  return arriba, abajo


def jerarquias(d):
  dibujarJerarquia(d, 160, 40, "EQUIPO", ("PORTÁTIL", "SOBREMESA"), True, True, "Exclusiva y total")
  dibujarJerarquia(d, 510, 40, "PRODUCTO", ("LIBRO", "DISCO"), True, False, "Exclusiva y parcial")
  dibujarJerarquia(d, 160, 310, "ANUNCIO", ("EN WEB", "EN PAPEL"), False, True, "Solapada y total")
  dibujarJerarquia(d, 510, 310, "PERSONA", ("SOCIO", "MONITOR"), False, False, "Solapada y parcial")
  return "Los cuatro tipos de jerarquía: exclusiva y total, exclusiva y parcial, solapada y total, y solapada y parcial"


# Dos relaciones entre las mismas entidades, con una restricción entre ellas
def dibujarRestriccion(d, x, arriba, relaciones, abajo, restriccion):
  a = d.entidad(x, 40, arriba)
  b = d.entidad(x, 270, abajo)
  piezas = [d.relacion(x - 92, 155, relaciones[0]), d.relacion(x + 92, 155, relaciones[1])]
  for signo, pieza in ((-1, piezas[0]), (1, piezas[1])):
    d.codo([(x + signo * a["ancho"] / 2, 40), (pieza["x"], 40), (pieza["x"], 155 - pieza["alto"] / 2)])
    d.codo([(x + signo * b["ancho"] / 2, 270), (pieza["x"], 270), (pieza["x"], 155 + pieza["alto"] / 2)])
  izquierda, derecha = piezas
  bordeIzquierdo = izquierda["x"] + izquierda["ancho"] / 2
  bordeDerecho = derecha["x"] - derecha["ancho"] / 2
  if restriccion == "exclusividad":
    d.arco(x - 112, 66, x, 112, x + 112, 66)
  elif restriccion == "inclusividad":
    d.arco(x + 92, 84, x, 116, x - 92, 84)
    d.punta(x - 60, 98, x - 92, 84)
  else:
    d.linea(bordeDerecho, 155, bordeIzquierdo, 155, discontinua=True)
    if restriccion == "inclusión":
      d.punta(bordeDerecho, 155, bordeIzquierdo, 155)
  d.texto(x, 322, restriccion[0].upper() + restriccion[1:], tamano=13, clase="numero")


def restricciones(d):
  dibujarRestriccion(d, 180, "PLAZA", ("Alquila", "Compra"), "CLIENTE", "exclusividad")
  dibujarRestriccion(d, 560, "PERSONA", ("Juega", "Arbitra"), "PARTIDO", "exclusión")
  return "Exclusividad entre Alquila y Compra, marcada con un arco, y exclusión entre Juega y Arbitra, con una línea discontinua"


def restriccionesInclusion(d):
  dibujarRestriccion(d, 180, "USUARIO", ("Compra", "Vende"), "PRODUCTO", "inclusividad")
  dibujarRestriccion(d, 560, "USUARIO", ("Compra", "Valora"), "PRODUCTO", "inclusión")
  return "Inclusividad entre Compra y Vende, con una flecha curva, e inclusión entre Compra y Valora, con una flecha recta discontinua"


# ---- Los ejercicios resueltos ----

def taller(d):
  cliente = d.entidad(90, 110, "CLIENTE")
  tiene = d.relacion(290, 110, "Tiene")
  bicicleta = d.entidad(500, 110, "BICICLETA")
  recibe = d.relacion(500, 260, "Recibe")
  reparacion = d.entidad(500, 400, "REPARACIÓN")
  usa = d.relacion(290, 400, "Usa")
  pieza = d.entidad(90, 400, "PIEZA")
  d.unir(tiene, cliente, "(1,1)")
  d.unir(tiene, bicicleta, "(1,N)", True)
  d.unir(recibe, bicicleta, "(1,1)")
  d.unir(recibe, reparacion, "(0,N)", True)
  d.unir(usa, reparacion, "(0,N)", True)
  d.unir(usa, pieza, "(0,N)", True)
  for pieza1, texto in ((tiene, "1:N"), (usa, "N:M")):
    d.texto(pieza1["x"], pieza1["y"] - 42, texto, tamano=13, clase="numero")
  d.texto(568, 265, "1:N", "start", 13, "numero")
  d.atributo(cliente, "arriba", "dni", "clave", -30)
  d.atributo(cliente, "arriba", "nombre", sitio=28)
  d.atributo(cliente, "abajo", "teléfono")
  d.atributo(bicicleta, "arriba", "num_bastidor", "clave", -34)
  d.atributo(bicicleta, "arriba", "marca", sitio=36)
  d.atributo(reparacion, "abajo", "num_parte", "clave", -40)
  d.atributo(reparacion, "abajo", "fecha", sitio=34)
  d.atributo(reparacion, "derecha", "avería")
  d.atributo(usa, "abajo", "cantidad")
  d.atributo(pieza, "abajo", "código", "clave", -40)
  d.atributo(pieza, "abajo", "nombre", sitio=12)
  d.atributo(pieza, "arriba", "precio")
  return "Taller de bicicletas: CLIENTE tiene BICICLETA (1:N), BICICLETA recibe REPARACIÓN (1:N) y REPARACIÓN usa PIEZA (N:M, con cantidad)"


def biblioteca(d):
  autor = d.entidad(90, 110, "AUTOR")
  escribe = d.relacion(300, 110, "Escribe")
  libro = d.entidad(520, 110, "LIBRO")
  tiene = d.relacion(520, 255, "Tiene", "ID")
  ejemplar = d.entidad(520, 410, "EJEMPLAR", debil=True)
  presta = d.relacion(300, 410, "Se presta a")
  socio = d.entidad(90, 410, "SOCIO")
  d.unir(escribe, autor, "(1,N)", True)
  d.unir(escribe, libro, "(1,N)", True)
  d.unir(tiene, libro, "(1,1)")
  d.unir(tiene, ejemplar, "(1,N)", True)
  d.unir(presta, ejemplar, "(0,N)", True)
  d.unir(presta, socio, "(0,N)", True)
  for pieza in (escribe, presta):
    d.texto(pieza["x"], pieza["y"] - 42, "N:M", tamano=13, clase="numero")
  d.texto(588, 260, "1:N", "start", 13, "numero")
  d.atributo(autor, "arriba", "cod_autor", "clave", -34)
  d.atributo(autor, "arriba", "nombre", sitio=34)
  d.atributo(libro, "arriba", "isbn", "clave", -30)
  d.atributo(libro, "arriba", "título", sitio=26)
  d.atributo(ejemplar, "abajo", "num_ejemplar", "parcial", -30)
  d.atributo(ejemplar, "abajo", "estado", sitio=42)
  d.atributo(presta, "abajo", "fecha_préstamo", "multivaluado", -36, 40)
  d.atributo(presta, "abajo", "fecha_devolución", "opcional", 36, 12)
  d.atributo(socio, "abajo", "num_socio", "clave", -34)
  d.atributo(socio, "abajo", "nombre", sitio=34)
  return "Biblioteca: AUTOR escribe LIBRO (N:M), LIBRO tiene EJEMPLAR, que es débil por identificación, y EJEMPLAR se presta a SOCIO (N:M)"


def festival(d):
  (grupo, dia, escenario), toca = dibujarTernaria(
    d, ("GRUPO", "DÍA", "ESCENARIO"), "Toca", ("(0,N)", "(0,N)", "(0,1)"), "N:M:1"
  )
  d.atributo(grupo, "arriba", "nombre", "clave", -30)
  d.atributo(grupo, "arriba", "estilo", sitio=28)
  d.atributo(dia, "arriba", "fecha", "clave")
  d.atributo(escenario, "izquierda", "cod_escenario", "clave", -9)
  d.atributo(escenario, "izquierda", "aforo", sitio=11)
  d.atributo(toca, "abajo", "hora", sitio=34, largo=8)
  return "Festival: relación ternaria Toca entre GRUPO, DÍA y ESCENARIO, N:M:1, con la hora como atributo"


def equipos(d):
  aula = d.entidad(90, 60, "AULA")
  esta = d.relacion(270, 60, "Está en")
  equipo = d.entidad(470, 60, "EQUIPO")
  portatil = d.entidad(370, 235, "PORTÁTIL")
  sobremesa = d.entidad(580, 235, "SOBREMESA")
  d.unir(esta, aula, "(1,1)")
  d.unir(esta, equipo, "(0,N)", True)
  d.texto(270, 18, "1:N", tamano=13, clase="numero")
  d.jerarquia(equipo, [portatil, sobremesa], True, True)
  d.atributo(aula, "abajo", "número", "clave", -28)
  d.atributo(aula, "abajo", "planta", sitio=28)
  d.atributo(equipo, "arriba", "num_serie", "clave", -36)
  d.atributo(equipo, "arriba", "marca", sitio=30)
  d.atributo(equipo, "derecha", "fecha_compra")
  d.atributo(portatil, "abajo", "pulgadas", sitio=-34)
  d.atributo(portatil, "abajo", "batería", sitio=34)
  d.atributo(sobremesa, "abajo", "tamaño_caja", sitio=-32)
  d.atributo(sobremesa, "abajo", "monitor", "opcional", 44)
  return "Inventario: EQUIPO está en AULA (1:N) y se divide en PORTÁTIL y SOBREMESA, una jerarquía exclusiva y total"


def cine(d):
  cineEntidad = d.entidad(80, 330, "CINE")
  tiene = d.relacion(250, 330, "Tiene", "ID")
  sala = d.entidad(430, 330, "SALA", debil=True)
  proyecta = d.relacion(430, 200, "Proyecta")
  pelicula, secuela = dibujarReflexiva(d, 190, 190, "PELÍCULA", "Es secuela de", "(0,1)", "(0,1)", "1:1")
  d.unir(tiene, cineEntidad, "(1,1)")
  d.unir(tiene, sala, "(1,N)", True)
  d.texto(250, 278, "1:N", tamano=13, clase="numero")
  d.unir(proyecta, sala, "(0,N)", True)
  unirPorDebajo(d, proyecta, pelicula, "(0,N)")
  d.texto(430, 158, "N:M", tamano=13, clase="numero")
  d.atributo(proyecta, "derecha", "fecha_hora", "multivaluado")
  d.atributo(cineEntidad, "abajo", "cod_cine", "clave", -30)
  d.atributo(cineEntidad, "abajo", "nombre", sitio=34)
  d.atributo(sala, "abajo", "num_sala", "parcial", -34)
  d.atributo(sala, "abajo", "aforo", sitio=30)
  d.atributo(pelicula, "abajo", "cod_película", "clave", -24)
  d.atributo(pelicula, "abajo", "título", sitio=42)
  return "Cadena de cines: CINE tiene SALA, débil por identificación; SALA proyecta PELÍCULA (N:M) y una PELÍCULA es secuela de otra (1:1)"


def redSocial(d):
  usuario, _ = dibujarReflexiva(d, 200, 190, "USUARIO", "Sigue a", "(0,N)", "(0,N)", "N:M")
  sube = d.relacion(200, 320, "Sube")
  foto = d.entidad(430, 320, "FOTO")
  gusta = d.relacion(430, 200, "Le gusta")
  d.unir(sube, usuario, "(1,1)")
  d.unir(sube, foto, "(0,N)", True)
  unirPorDebajo(d, gusta, usuario, "(0,N)")
  d.unir(gusta, foto, "(0,N)", True)
  d.texto(430, 158, "N:M", tamano=13, clase="numero")
  d.texto(128, 325, "1:N", "end", 13, "numero")
  d.atributo(usuario, "izquierda", "alias", "clave", 12, 56)
  d.atributo(usuario, "abajo", "correo", "alternativa", -36, 14)
  d.atributo(foto, "abajo", "cod_foto", "clave", -34)
  d.atributo(foto, "abajo", "fecha", sitio=24)
  d.atributo(foto, "derecha", "texto", "opcional")
  return "Red social: USUARIO sigue a USUARIO (N:M), sube FOTO (1:N) y a un USUARIO le gusta una FOTO (N:M)"


DIAGRAMAS = {
  "ejemplo": ejemplo,
  "simbolos": simbolos,
  "atributos": atributos,
  "participacion": participacion,
  "uno-a-uno": unoAUno,
  "uno-a-muchos": unoAMuchos,
  "muchos-a-muchos": muchosAMuchos,
  "reflexiva": reflexiva,
  "ternaria": ternaria,
  "tres-binarias": tresBinarias,
  "debil-existencia": debilExistencia,
  "debil-identificacion": debilIdentificacion,
  "jerarquias": jerarquias,
  "restricciones": restricciones,
  "restricciones-inclusion": restriccionesInclusion,
  "ejercicio-taller": taller,
  "ejercicio-biblioteca": biblioteca,
  "ejercicio-festival": festival,
  "ejercicio-equipos": equipos,
  "ejercicio-cine": cine,
  "ejercicio-red-social": redSocial,
}


def main():
  DESTINO.mkdir(parents=True, exist_ok=True)
  for nombre, dibujar in DIAGRAMAS.items():
    diagrama = Diagrama()
    titulo = dibujar(diagrama)
    svg, ancho, alto = diagrama.crearSvg(titulo)
    (DESTINO / (nombre + ".svg")).write_text(svg, encoding="utf-8", newline="\n")
    print("  %-26s %4d x %d" % (nombre, ancho, alto))


main()
