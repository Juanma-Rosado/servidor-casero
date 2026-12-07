# Monta la guía de Java (web/portfolio/guia-java/index.html) a partir de plantilla.html.
#
# Cada {{CODIGO:Nombre}} de la plantilla se cambia por soluciones/Nombre.java, escapado
# para HTML y dentro de un desplegable «Ver mi solución». Así el código de la web es
# el mismo que se compila y se prueba.
#
# Para añadir un ejercicio: escribe la solución en soluciones/, pruébala con
#   java soluciones/Nombre.java
# pon {{CODIGO:Nombre}} en la plantilla y vuelve a ejecutar este script:
#   python scripts/guia-java/montar.py

import html
import re
from pathlib import Path

carpeta = Path(__file__).parent
destino = carpeta.parent.parent / "web" / "portfolio" / "guia-java" / "index.html"
plantilla = (carpeta / "plantilla.html").read_text(encoding="utf-8")


# Devuelve el desplegable con la solución de un ejercicio
def bloqueSolucion(coincidencia):
  nombre = coincidencia.group(1)
  codigo = (carpeta / "soluciones" / (nombre + ".java")).read_text(encoding="utf-8").strip("\n")
  return (
    '<details class="solucion">\n'
    '      <summary>Ver mi solución <span>' + nombre + '.java</span></summary>\n'
    '      <pre data-lenguaje="java"><code>' + html.escape(codigo, quote=False) + '</code></pre>\n'
    '    </details>'
  )


resultado, cambios = re.subn(r"\{\{CODIGO:(\w+)\}\}", bloqueSolucion, plantilla)
destino.parent.mkdir(parents=True, exist_ok=True)
destino.write_text(resultado, encoding="utf-8", newline="\n")
print("Guía montada con %d soluciones: %s" % (cambios, destino))
