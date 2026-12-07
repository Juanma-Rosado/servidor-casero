# Monta la guía de HTML (web/portfolio/guia-html/index.html) a partir de plantilla.html.
#
# Cada {{EJEMPLO:nombre:alto}} de la plantilla se cambia por:
#  - el resultado en vivo: un iframe con web/portfolio/guia-html/ejemplos/nombre.html,
#    de «alto» píxeles, y un enlace para abrirlo en otra pestaña;
#  - el desplegable «Ver mi solución» con el código de ese mismo archivo, escapado para HTML.
# Así el código que se lee es el mismo que se ve funcionando.
#
# El iframe va con sandbox: el ejemplo puede ejecutar su JavaScript y validar formularios,
# pero no puede tocar la guía. Con {{EJEMPLO:nombre:alto:sin-sandbox}} va sin él:
# hace falta en los ejercicios de PDF, porque el navegador no enseña PDF dentro de un sandbox.
#
# Para añadir un ejercicio: guarda la solución en web/portfolio/guia-html/ejemplos/,
# pon {{EJEMPLO:nombre:alto}} en la plantilla y vuelve a ejecutar este script:
#   python scripts/guia-html/montar.py

import html
import re
from pathlib import Path

carpeta = Path(__file__).parent
carpetaGuia = carpeta.parent.parent / "web" / "portfolio" / "guia-html"
destino = carpetaGuia / "index.html"
plantilla = (carpeta / "plantilla.html").read_text(encoding="utf-8")


# Devuelve el resultado en vivo y el desplegable con la solución de un ejercicio
def bloqueEjemplo(coincidencia):
  nombre = coincidencia.group(1)
  alto = coincidencia.group(2)
  conSandbox = coincidencia.group(3) is None
  archivo = nombre + ".html"
  codigo = (carpetaGuia / "ejemplos" / archivo).read_text(encoding="utf-8").strip("\n")
  sandbox = ' sandbox="allow-scripts allow-forms"' if conSandbox else ""
  return (
    '<figure class="resultado">\n'
    '      <figcaption>Resultado <a href="ejemplos/' + archivo + '" target="_blank" rel="noopener">Abrir en otra pestaña</a></figcaption>\n'
    '      <iframe src="ejemplos/' + archivo + '" title="Resultado de ' + archivo + '" height="' + alto + '" loading="lazy"' + sandbox + '></iframe>\n'
    '    </figure>\n'
    '    <details class="solucion">\n'
    '      <summary>Ver mi solución <span>' + archivo + '</span></summary>\n'
    '      <pre data-lenguaje="html"><code>' + html.escape(codigo, quote=False) + '</code></pre>\n'
    '    </details>'
  )


resultado, cambios = re.subn(r"\{\{EJEMPLO:([\w-]+):(\d+)(:sin-sandbox)?\}\}", bloqueEjemplo, plantilla)
destino.write_text(resultado, encoding="utf-8", newline="\n")
print("Guía montada con %d ejemplos: %s" % (cambios, destino))
