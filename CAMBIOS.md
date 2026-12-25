# Registro de cambios

Un resumen de lo que voy cambiando en el servidor y en la web. Cómo está montado cada paso lo explico en la guía: https://juanmarosado.com/servidor/

## 2026-12-25 · La copia de Nextcloud avisa si falla
- Si la base de datos no responde, la copia de la noche da error, no borra las anteriores y me llega un aviso. Antes se daba por buena aunque estuviera vacía.

## 2026-12-25 · Cuatro guías más y repaso de las que había
- Guía nueva de comandos de Linux, con ejercicios resueltos y una calculadora de permisos.
- Guía nueva de comandos de CMD, con ejercicios resueltos y un probador de comodines.
- Guía nueva de planificación de procesos, con ejercicios resueltos y un simulador.
- Guía nueva con 52 ejercicios de Python resueltos.
- Cuatro capítulos más en la guía de Ubuntu Server: tareas programadas, con un probador de crontab, añadir un disco, cuotas y copias de seguridad.
- He repasado las guías publicadas: ejemplos corregidos, títulos más claros y enlaces entre ellas.
- En la guía del servidor he puesto varios pasos que faltaban.
- En el móvil, el índice de las guías ya se puede cerrar. Proyectos tiene un índice y todas las guías juntas.

## 2026-12-25 · Guías de subredes y de diagramas de clases
- Guía nueva de subredes y VLSM, con ejercicios resueltos y una calculadora para comprobar las cuentas.
- Guía nueva de diagramas de clases UML: qué significa cada flecha, ejercicios resueltos y cómo sacar el código Java con Modelio.

## 2026-12-24 · Menos anuncios en la tele
- AdGuard bloquea también dos direcciones de anuncios y estadísticas de la tele.

## 2026-12-24 · Ubuntu Server, entidad-relación, Git y más Java
- Guía nueva de Ubuntu Server, con mis prácticas de Servicios en Red de SMR repetidas con la versión 26.04.
- Guía nueva del modelo entidad-relación: diagramas, paso a tablas, normalización y ejercicios resueltos.
- Guía nueva de Git y GitHub, con los errores que salen al empezar.
- La guía de Java tiene cuatro capítulos más: crear clases, herencia, planes de pruebas y JUnit.

## 2026-12-24 · Guías nuevas y más completas
- Guía nueva de Active Directory: las prácticas que hice en SMR, repetidas con Windows Server 2025.
- La guía de dual boot sirve ya para un PC con Windows instalado, con Linux Mint 27. La práctica en VirtualBox tiene su página.
- Las guías de Java y HTML tienen una página por tema, con más teoría y más ejemplos.
- Dos páginas nuevas de la guía del servidor: los avisos de Proxmox por Telegram y WordPress con demasiadas redirecciones.
- En la guía del servidor se puede buscar con Ctrl + F en todos los capítulos a la vez.
- La web avisa a Bing cuando publico algo.

## 2026-12-23 · Esta web, en Proyectos
- Esta web tiene su propia ficha: cómo está hecha y qué aprendí con ella. En la portada van primero los dos proyectos que siguen en marcha.
- La foto de la guía de Java enseñaba código PHP: ahora es Java de verdad. Proyectos enlaza también a mis ejercicios de Java y de Python.
- El formulario de contacto avisa del servicio externo por el que pasa el mensaje.
- La ficha de Reserfy dice ya qué parte hice yo.

## 2026-12-22 · Actualizaciones del nodo
- Instaladas las actualizaciones de Proxmox y de seguridad. El kernel nuevo entra en el próximo reinicio.

## 2026-12-22 · Avisos nuevos y limpieza en el servidor
- El servidor avisa por Telegram si un disco pierde la conexión, queda poco espacio, falta una copia o el certificado no se renueva. Uno de los discos llevaba cinco días fallando sin que nadie avisara: toca revisar su cable.
- Borradas las imágenes de Docker antiguas, que hacían crecer las copias de cada noche. Los dos fallos están en la guía como errores reales.

## 2026-12-22 · Mejoras en la web
- La guía de Windows 11 y Linux Mint se llama ahora «Dual boot», que es como la busca la gente.
- En las guías, las capturas se amplían también con el teclado, y el móvil descarga fotos de portada más ligeras.
- El navegador ya no enseña páginas antiguas después de publicar una nueva.
- Las páginas se abren también sin escribir el .html, y el README explica todo lo que hay en el repositorio.

## 2026-12-17 · Fotos de portada en Proyectos
- Cada proyecto tiene ahora una foto de portada. Las capturas reales siguen debajo.

## 2026-12-17 · Repaso de la web
- La portada tiene ahora botones para descargar el CV y para contactar, y en Novedades solo quedan las cinco más importantes.
- Erratas corregidas en Proyectos y en las guías de Java y HTML, y cada guía enlaza ya a todas las demás.

## 2026-12-17 · CV actualizado
- El CV que se descarga de la web ya no indica fechas de disponibilidad para las prácticas.

## 2026-12-13 · AdGuard Home 1.0 y un servidor más silencioso
- AdGuard Home actualizado a la 1.0.
- El ventilador de la CPU iba al 50 % aunque el servidor estuviera parado. Ahora sigue una curva más suave que se aplica en cada arranque. En una prueba de carga la CPU se calentó demasiado: toca limpiar el disipador y cambiar la pasta térmica.

## 2026-12-13 · Imágenes Docker actualizadas
- Nextcloud, MariaDB, WordPress, nginx, Portainer, Uptime Kuma, Homepage, Mailpit, Nginx Proxy Manager y cloudflared, a su última versión.
- Nextcloud arrancaba antes que su base de datos y la actualización se quedaba a medias. Ahora espera a que la base responda. Está en la guía como error real.

## 2026-12-13 · Pruebas de restauración
- Probé que las copias sirven: restauré la de AdGuard y la base de datos de Nextcloud en máquinas de prueba, y comprobé que los archivos de copia están enteros. La guía explica cómo hacerlo.
- La primera imagen de Proyectos carga antes.

## 2026-12-13 · Revisión del servidor y actualizaciones
- Revisados los discos, las copias y los servicios: todo bien, salvo un disco que sigue perdiendo la conexión de vez en cuando y al que le toca cambiar el cable.
- Instaladas las actualizaciones de seguridad del nodo y un kernel nuevo, con un reinicio de unos minutos.

## 2026-12-13 · Ejemplos de HTML válidos y repaso de la web
- Los formularios de la guía de HTML ya no llevan `action=""`, que no es HTML válido, y la guía explica por qué. También corregidos un desplegable obligatorio y dos anchos en porcentaje.
- Descripciones más cortas en Proyectos y en la guía de HTML, para que los buscadores no las corten. Revisados en toda la web los enlaces, el contraste, el móvil y la accesibilidad.

## 2026-12-07 · Guía nueva: aprender HTML desde cero
- Una guía con el tema de HTML de Lenguajes de Marcas de DAW: 35 ejercicios con mis soluciones para copiar. En 33 se ve el resultado funcionando dentro de la guía, y los formularios se pueden probar.
- Los ejemplos tienen sus propias reglas de seguridad en el servidor, solo para su carpeta, y se enseñan aislados del resto de la web.
- La guía sale en Proyectos, en la portada y en la imagen para compartir la web. La guía del servidor explica la excepción.

## 2026-12-07 · Guía nueva: aprender Java desde cero
- Una guía con los temas 1 a 3 de Programación de DAW: 25 ejercicios con mis soluciones, probadas con Java 25 y con botón para copiarlas. Se irá ampliando con cada tema.
- La guía sale en Proyectos, en la portada y en la imagen para compartir la web.

## 2026-12-07 · Proyecto nuevo: un dominio de Windows Server
- Las prácticas de Sistemas Operativos en Red de SMR, en Proyectos: Active Directory, PowerShell, directivas de grupo, Ubuntu en el dominio y dos dominios con una relación de confianza.
- La página de Proyectos agrupa los trabajos en tres secciones: personales, DAW y SMR.
- La imagen que sale al compartir la web muestra ya los cuatro proyectos.

## 2026-11-30 · Web más segura y más pulida
- El navegador solo carga lo que viene de la propia web (cabecera CSP), probado antes en todas las páginas sin bloquear nada.
- Archivo security.txt para avisar de fallos de seguridad, color de la barra del móvil, texto alternativo de la imagen al compartir y dos novedades nuevas en la portada.

## 2026-11-29 · Las demos de Reserfy fuera de Google
- Las dos webs de demostración de Reserfy piden a los buscadores que no las indexen. Se pueden seguir visitando desde Proyectos.

## 2026-11-29 · La web carga más rápido al volver
- El navegador guarda los estilos, las fuentes y las imágenes, y cada página tiene una sola dirección.

## 2026-11-28 · Capturas de Jellyfin en la guía
- La guía de Jellyfin tiene ahora capturas del proxy y de la biblioteca, y el error de las películas que no aparecían.

## 2026-11-27 · Jellyfin para ver las películas en casa
- Las películas del servidor antiguo están ahora en Jellyfin, solo desde casa o por la VPN. Van en un disco aparte que no entra en las copias, porque se pueden recuperar.

## 2026-11-27 · Mejoras para los buscadores
- Títulos y descripciones más claros, y la guía de arranque dual con su propia imagen para compartir.
- Más información para los buscadores en Sobre mí, Proyectos, Contacto y las guías.
- La letra principal carga antes.

## 2026-11-27 · El aviso de las copias vuelve a llegar
- El aviso diario de las copias no llegaba a Telegram porque el mensaje era demasiado largo. Ahora llega con un resumen.
- Los avisos llevan un emoji según si todo fue bien o falló, y el de las copias es una sola línea.

## 2026-11-26 · Copia en un pendrive cifrado
- Cada noche se guarda la última copia de cada máquina en un pendrive cifrado enchufado al servidor. Si falla, avisa por Telegram.

## 2026-11-26 · Mi CV para descargar
- El CV en PDF se puede descargar desde Sobre mí y Contacto, en español y en inglés.
- El nivel de inglés pasa a B1, como en el CV.

## 2026-11-26 · Mejor para los buscadores y página de error en inglés
- El mapa del sitio indica qué página en español corresponde a cada una en inglés.
- La portada en inglés lleva los mismos datos para buscadores que la española.
- La página de error 404 también está en inglés.

## 2026-11-26 · Lo que aprendí en cada proyecto y formulario que envía
- Cada proyecto cuenta ahora lo que aprendí haciéndolo, en español y en inglés.
- El formulario de contacto envía los mensajes de verdad. Si falla, abre el programa de correo.

## 2026-11-26 · Sobre mí: mis prácticas de primero
- APP Parque del Oeste fueron mis prácticas de 1.º de SMR, no un trabajo. Lo he corregido en español y en inglés.

## 2026-11-26 · Repositorio con menos detalles del servidor
- Fuera del repositorio las reglas del firewall, la configuración de cada máquina y las IP de casa. Siguen en mi PC.

## 2026-11-26 · Portfolio más accesible y registro de cambios más corto
- Enlace «Saltar al contenido» para quien navega con el teclado, y errores del formulario que se leen bien con lector de pantalla.
- En la portada, una lista corta de novedades en vez de este registro.
- Este registro pasa a ser un resumen. El detalle lo guardo yo.

## 2026-11-26 · Guías con el estilo del portfolio
- Las dos guías comparten colores, fuentes y modo claro/oscuro con el portfolio.
- Icono e imagen para redes nuevos.

## 2026-11-26 · Portfolio nuevo
- Diseño más sencillo, modo claro y oscuro, y versión en inglés.
- Reserfy: el aviso de demo enlaza a su ficha nueva.

## 2026-11-26 · Reserfy: formulario y seguridad
- Protección del formulario de reservas contra robots y repaso de la seguridad de WordPress.

## 2026-11-25 · Reserfy publicado
- Vuelven a estar en línea las dos webs del proyecto: la de Reserfy y la del restaurante de ejemplo, Échale Queso.
- Échale Queso recupera sus fotos y textos originales, y tiene mapa y horario.

## 2026-11-24 · Revisión de seguridad y copias
- Repaso de la seguridad del servidor y actualizaciones pendientes.
- Avisos del servidor solo por Telegram.
- Prueba de restauración de una copia, para comprobar que sirven.
- Script preparado para una copia fuera de casa (aún sin usar).

## 2026-11-24 · Web: buscadores y comprobaciones
- Mapa del sitio, página 404 y datos para buscadores.
- Las guías comparten el código común y un script comprueba la web antes de publicarla.
- Formulario de contacto preparado para enviar sin abrir el correo.

## 2026-11-23 · Guía nueva: Windows 11 y Linux Mint
- Guía de la práctica de arranque dual, y proyectos ordenados por fecha.
- Capturas en WebP para que carguen más rápido.

## 2026-11-22 · Repositorio y mantenimiento
- Repositorio en GitHub, sin contraseñas ni datos personales.
- Código y comentarios con el estilo de clase.
- Revisión del servidor: copias, avisos, SSH, discos y actualizaciones.
- Contenedores con versión fija.

## 2026-11-22 · Guía del servidor publicada
- Primera versión de la guía en https://juanmarosado.com/servidor/ y del portfolio con el servidor como primer proyecto.
