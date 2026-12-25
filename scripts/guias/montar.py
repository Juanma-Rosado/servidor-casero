# Monta las guías de la web. De cada guía salen varias páginas: una por capítulo.
#
# Cada guía tiene su carpeta en scripts/guias/ con dos ficheros:
#  - guia.json: el nombre, la carpeta de la web, las fechas y la imagen para redes.
#  - capitulos.html: todos los capítulos seguidos, cada uno dentro de un <article>.
# La cabecera, el índice y el pie son iguales en todas y están en pagina.html.
#
# Cada <article> lleva estos datos:
#  - data-ruta: su carpeta dentro de la guía. Vacía, va en la página principal.
#  - data-nombre: cómo sale en el índice.
#  - data-titulo y data-descripcion: lo que enseña Google.
#  - data-antes: el nombre que tenía cuando la guía era una sola página (opcional).
#    Si junta varios capítulos de antes, van todos separados por espacios.
#
# Dentro de un capítulo se puede poner:
#  - {{CODIGO:Nombre}}: el desplegable con soluciones/Nombre.java.
#  - {{EJEMPLO:nombre:alto}}: el resultado en vivo de ejemplos/nombre.html y su código.
#    Con {{EJEMPLO:nombre:alto:sin-sandbox}} va sin encerrar: hace falta en los PDF.
#  - {{VISTA:nombre:alto}}: solo el resultado en vivo, sin la solución.
#  - {{REVISION}}: la fecha de la última revisión.
# Así el código que se lee es el mismo que se ejecuta.
#
# Al terminar pone todas las páginas en sitemap.xml, con la fecha de su guía.
#
# Uso (desde la raíz del repositorio):
#   python scripts/guias/montar.py         monta todas
#   python scripts/guias/montar.py java    monta solo la de Java

import html
import json
import re
import sys
import unicodedata
from pathlib import Path

CARPETA = Path(__file__).resolve().parent
WEB = CARPETA.parent.parent / "web" / "portfolio"
DOMINIO = "https://juanmarosado.com"
MESES = [
  "enero", "febrero", "marzo", "abril", "mayo", "junio",
  "julio", "agosto", "septiembre", "octubre", "noviembre", "diciembre",
]

# Las guías que se enlazan en el pie de cada página
GUIAS = [
  ("/guia-java/", "aprender Java desde cero"),
  ("/guia-html/", "aprender HTML desde cero"),
  ("/guia-entidad-relacion/", "modelo entidad-relación con ejercicios resueltos"),
  ("/guia-diagrama-de-clases/", "diagrama de clases UML con ejercicios resueltos"),
  ("/guia-git/", "Git y GitHub para empezar"),
  ("/servidor/", "servidor casero con Proxmox VE"),
  ("/guia-dual-w11-mint/", "dual boot de Windows 11 y Linux Mint"),
  ("/guia-active-directory/", "Active Directory en Windows Server 2025"),
  ("/guia-ubuntu-server/", "Ubuntu Server en VirtualBox"),
  ("/guia-subredes/", "subredes y VLSM paso a paso"),
  ("/guia-planificacion-de-procesos/", "planificación de procesos con simulador"),
  ("/guia-linux/", "comandos de Linux con ejercicios resueltos"),
  ("/guia-cmd/", "comandos de CMD con ejercicios resueltos"),
  ("/guia-python/", "ejercicios de Python resueltos"),
]


# "2026-12-24" → "24 de diciembre de 2026"
def fechaLarga(fecha):
  anio, mes, dia = fecha.split("-")
  return "%d de %s de %s" % (int(dia), MESES[int(mes) - 1], anio)


# "¿Qué es un bucle?" → "que-es-un-bucle", para usarlo como id
def crearIdentificador(texto):
  sinTildes = unicodedata.normalize("NFD", texto).encode("ascii", "ignore").decode()
  return re.sub(r"[^a-z0-9]+", "-", sinTildes.lower()).strip("-")


def quitarEtiquetas(texto):
  return re.sub(r"<[^>]+>", "", texto).strip()


# Separa los <article> de capitulos.html y saca sus datos
def leerCapitulos(texto):
  capitulos = []
  for atributos, contenido in re.findall(r"<article\b([^>]*)>(.*?)</article>", texto, re.S):
    datos = {nombre: html.unescape(valor) for nombre, valor in re.findall(r'data-([\w-]+)="([^"]*)"', atributos)}
    datos["contenido"] = contenido.strip("\n")
    capitulos.append(datos)
  return capitulos


def leerGuia(carpeta):
  guia = json.loads((carpeta / "guia.json").read_text(encoding="utf-8"))
  guia["origen"] = carpeta
  guia["destino"] = WEB / guia["carpeta"]
  guia["capitulos"] = leerCapitulos((carpeta / "capitulos.html").read_text(encoding="utf-8"))
  return guia


def direccionDe(guia, capitulo):
  ruta = "/" + guia["carpeta"] + "/"
  if capitulo["ruta"]:
    ruta += capitulo["ruta"] + "/"
  return ruta


# El desplegable con la solución de un ejercicio
def crearSolucion(archivo, lenguaje, codigo):
  return (
    '<details class="solucion">\n'
    '      <summary>Ver mi solución <span>' + archivo + '</span></summary>\n'
    '      <pre data-lenguaje="' + lenguaje + '"><code>' + html.escape(codigo.strip("\n"), quote=False) + '</code></pre>\n'
    '    </details>'
  )


# El código de una solución de Python, sin desplegable: va dentro de uno que lleva también explicación
def crearPrograma(codigo):
  return '<pre data-lenguaje="python"><code>' + html.escape(codigo.strip("\n"), quote=False) + '</code></pre>'


# El resultado en vivo de un ejemplo de HTML, dentro de un iframe.
# Con sandbox puede ejecutar su JavaScript, pero no puede tocar la guía.
def crearVista(guia, nombre, alto, conSandbox):
  archivo = nombre + ".html"
  ruta = "/" + guia["carpeta"] + "/ejemplos/" + archivo
  sandbox = ' sandbox="allow-scripts allow-forms"' if conSandbox else ""
  return (
    '<figure class="resultado">\n'
    '      <figcaption>Resultado <a href="' + ruta + '" target="_blank" rel="noopener">Abrir en otra pestaña</a></figcaption>\n'
    '      <iframe src="' + ruta + '" title="Resultado de ' + archivo + '" height="' + alto + '" loading="lazy"' + sandbox + '></iframe>\n'
    '    </figure>'
  )


# Cambia {{CODIGO}}, {{PROGRAMA}}, {{EJEMPLO}} y {{VISTA}} por lo que toca
def ponerCodigo(guia, contenido):
  def ponerSolucion(coincidencia):
    archivo = coincidencia.group(1) + ".java"
    codigo = (guia["origen"] / "soluciones" / archivo).read_text(encoding="utf-8")
    return crearSolucion(archivo, "java", codigo)

  def ponerPrograma(coincidencia):
    archivo = coincidencia.group(1) + ".py"
    return crearPrograma((guia["origen"] / "soluciones" / archivo).read_text(encoding="utf-8"))

  def ponerEjemplo(coincidencia):
    tipo, nombre, alto, sinSandbox = coincidencia.groups()
    bloque = crearVista(guia, nombre, alto, sinSandbox is None)
    if tipo == "EJEMPLO":
      codigo = (guia["destino"] / "ejemplos" / (nombre + ".html")).read_text(encoding="utf-8")
      bloque += "\n    " + crearSolucion(nombre + ".html", "html", codigo)
    return bloque

  contenido = contenido.replace("{{REVISION}}", fechaLarga(guia["revisada"]))
  contenido = re.sub(r"\{\{CODIGO:(\w+)\}\}", ponerSolucion, contenido)
  contenido = re.sub(r"\{\{PROGRAMA:(\w+)\}\}", ponerPrograma, contenido)
  return re.sub(r"\{\{(EJEMPLO|VISTA):([\w-]+):(\d+)(:sin-sandbox)?\}\}", ponerEjemplo, contenido)


# Pone un id a cada <h2> que no lo tenga, para poder enlazarlo desde el índice
def ponerIdentificadores(contenido):
  def ponerId(coincidencia):
    atributos, texto = coincidencia.groups()
    if "id=" in atributos:
      return coincidencia.group(0)
    # Un título puede llevar signos escritos como &gt;, que en el id no pintan nada
    identificador = crearIdentificador(html.unescape(quitarEtiquetas(texto)))
    return '<h2 id="%s"%s>%s</h2>' % (identificador, atributos, texto)

  return re.sub(r"<h2([^>]*)>(.*?)</h2>", ponerId, contenido, flags=re.S)


# Los apartados de la página: los <h2> y, debajo de «Ejercicios», cada ejercicio
def buscarApartados(contenido):
  apartados = []
  patron = r'<h2 id="([^"]+)"[^>]*>(.*?)</h2>|<section class="ejercicio" id="([^"]+)">\s*<h3[^>]*>(.*?)</h3>'
  for idTitulo, titulo, idEjercicio, ejercicio in re.findall(patron, contenido, re.S):
    if idTitulo:
      apartados.append((idTitulo, quitarEtiquetas(titulo)))
    else:
      apartados.append((idEjercicio, quitarEtiquetas(ejercicio).replace("Ejercicio ", "")))
  return apartados


# El índice de la izquierda: todos los capítulos y, en el que estás, sus apartados
def crearIndice(guia, actual, apartados):
  lineas = []
  for numero, capitulo in enumerate(guia["capitulos"]):
    esActual = capitulo is actual
    antes = ' data-antes="%s"' % capitulo["antes"] if capitulo.get("antes") else ""
    marca = ' aria-current="page"' if esActual else ""
    lineas.append(
      '      <li><a href="%s"%s%s><span class="numero">%02d</span><span>%s</span></a>'
      % (direccionDe(guia, capitulo), antes, marca, numero, html.escape(capitulo["nombre"], quote=False))
    )
    if esActual and len(apartados) > 1:
      lineas.append('        <ol class="indice__apartados">')
      for identificador, texto in apartados:
        lineas.append('          <li><a href="#%s">%s</a></li>' % (identificador, texto))
      lineas.append("        </ol>")
    lineas[-1] += "</li>"
  return "\n".join(lineas)


# Inicio › Guía › Capítulo, encima del título
def crearMigas(guia, capitulo):
  migas = ['<a href="/">Inicio</a>']
  if guia.get("dentroDe"):
    migas.append('<a href="%s">%s</a>' % (guia["dentroDe"]["ruta"], guia["dentroDe"]["nombre"]))
  if capitulo["ruta"]:
    migas.append('<a href="/%s/">%s</a>' % (guia["carpeta"], guia["nombreCorto"]))
    migas.append(html.escape(capitulo["nombre"], quote=False))
  else:
    migas.append(guia["nombreCorto"])
  return '<nav class="migas" aria-label="Dónde estás">' + " › ".join(migas) + "</nav>"


# Los enlaces al capítulo anterior y al siguiente
def crearPaginador(guia, capitulo):
  capitulos = guia["capitulos"]
  if len(capitulos) == 1:
    return ""
  posicion = capitulos.index(capitulo)
  partes = ['  <nav class="paginador" aria-label="Capítulo anterior y siguiente">']
  if posicion > 0:
    anterior = capitulos[posicion - 1]
    partes.append('    <a href="%s"><small>← Anterior</small>%s</a>' % (direccionDe(guia, anterior), anterior["nombre"]))
  else:
    # Un hueco vacío, para que el siguiente quede a la derecha
    partes.append("    <span></span>")
  if posicion < len(capitulos) - 1:
    siguiente = capitulos[posicion + 1]
    partes.append('    <a class="siguiente" href="%s"><small>Siguiente →</small>%s</a>' % (direccionDe(guia, siguiente), siguiente["nombre"]))
  partes.append("  </nav>")
  return "\n".join(partes)


# Los datos que leen los buscadores: el artículo y las migas de pan
def crearDatos(guia, capitulo):
  direccion = DOMINIO + direccionDe(guia, capitulo)
  persona = DOMINIO + "/#persona"
  articulo = {
    "@type": "TechArticle",
    "headline": capitulo["titulo"],
    "description": capitulo["descripcion"],
    "image": DOMINIO + guia["imagen"],
    "url": direccion,
    "mainEntityOfPage": direccion,
    "inLanguage": "es",
    "datePublished": capitulo.get("publicada", guia["publicada"]),
    "dateModified": guia["revisada"],
    "author": {
      "@type": "Person",
      "@id": persona,
      "name": "Juanma Rosado Trujillo",
      "url": DOMINIO + "/sobre-mi.html",
    },
    "publisher": {"@id": persona},
  }
  pasos = [("Inicio", DOMINIO + "/")]
  if guia.get("dentroDe"):
    pasos.append((guia["dentroDe"]["nombre"], DOMINIO + guia["dentroDe"]["ruta"]))
  pasos.append((guia["nombreCorto"], DOMINIO + "/" + guia["carpeta"] + "/"))
  if capitulo["ruta"]:
    pasos.append((capitulo["nombre"], direccion))
  migas = {
    "@type": "BreadcrumbList",
    "itemListElement": [
      {"@type": "ListItem", "position": posicion, "name": nombre, "item": enlace}
      for posicion, (nombre, enlace) in enumerate(pasos, 1)
    ],
  }
  datos = {"@context": "https://schema.org", "@graph": [articulo, migas]}
  return json.dumps(datos, ensure_ascii=False, indent=2)


def montarPagina(guia, capitulo, plantilla):
  contenido = ponerIdentificadores(ponerCodigo(guia, capitulo["contenido"]))
  otras = ['<a href="%s">%s</a>' % (ruta, nombre) for ruta, nombre in GUIAS if ruta != "/" + guia["carpeta"] + "/"]
  estilos = '<link rel="stylesheet" href="%s">\n' % guia["estilos"] if guia.get("estilos") else ""
  nota = " " + guia["notaLicencia"] if guia.get("notaLicencia") else ""
  huecos = {
    "TITULO": html.escape(capitulo["titulo"]),
    "DESCRIPCION": html.escape(capitulo["descripcion"]),
    "DIRECCION": DOMINIO + direccionDe(guia, capitulo),
    "IMAGEN": DOMINIO + guia["imagen"],
    "TEXTO_IMAGEN": html.escape(guia["textoImagen"]),
    "DATOS": crearDatos(guia, capitulo),
    "ESTILOS": estilos,
    "CAPITULO": html.escape(capitulo["nombre"], quote=False),
    "NOMBRE": guia["nombre"],
    "NOMBRE_CORTO": guia["nombreCorto"],
    "SUBTITULO": guia["subtitulo"],
    "INDICE": crearIndice(guia, capitulo, buscarApartados(contenido)),
    "MIGAS": crearMigas(guia, capitulo),
    "CONTENIDO": '<article class="capitulo visible">\n' + contenido + "\n</article>",
    "PAGINADOR": crearPaginador(guia, capitulo),
    "NOTA_LICENCIA": nota,
    "REVISION": fechaLarga(guia["revisada"]),
    "OTRAS_GUIAS": " · ".join(otras),
  }
  pagina = re.sub(r"\{\{([A-Z_]+)\}\}", lambda hueco: huecos[hueco.group(1)], plantilla)
  destino = guia["destino"] / capitulo["ruta"] / "index.html"
  destino.parent.mkdir(parents=True, exist_ok=True)
  destino.write_text(pagina, encoding="utf-8", newline="\n")
  return len(re.findall(r"\w+", quitarEtiquetas(contenido)))


# Escribe en el sitemap las páginas de todas las guías, entre las dos marcas
def actualizarSitemap(guias):
  lineas = []
  for guia in guias:
    for capitulo in guia["capitulos"]:
      lineas.append(
        "  <url>\n    <loc>%s</loc>\n    <lastmod>%s</lastmod>\n  </url>\n"
        % (DOMINIO + direccionDe(guia, capitulo), guia["revisada"])
      )
  ruta = WEB / "sitemap.xml"
  inicio = "  <!-- Guías: este trozo lo escribe scripts/guias/montar.py -->\n"
  fin = "  <!-- Fin de las guías -->\n"
  antes, resto = ruta.read_text(encoding="utf-8").split(inicio)
  despues = resto.split(fin)[1]
  ruta.write_text(antes + inicio + "".join(lineas) + fin + despues, encoding="utf-8", newline="\n")


def main():
  plantilla = (CARPETA / "pagina.html").read_text(encoding="utf-8")
  todas = [leerGuia(fichero.parent) for fichero in sorted(CARPETA.glob("*/guia.json"))]
  elegidas = sys.argv[1:]
  for guia in todas:
    if elegidas and guia["origen"].name not in elegidas:
      continue
    print("/" + guia["carpeta"] + "/")
    for capitulo in guia["capitulos"]:
      palabras = montarPagina(guia, capitulo, plantilla)
      print("  %-28s %5d palabras   %2d letras de título" % (capitulo["ruta"] or "(portada)", palabras, len(capitulo["titulo"])))
  actualizarSitemap(todas)


main()
