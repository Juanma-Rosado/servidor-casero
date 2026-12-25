// guia.js: código común de las guías.
// Índice, botones de copiar y capturas que se amplían.
// El botón de modo claro/oscuro lo lleva /js/main.js, el mismo del portfolio.

// Título de la página tal como viene en el HTML: es el que ven los buscadores en el inicio
const TITULO_PAGINA = document.title;

const capitulos = [...document.querySelectorAll(".capitulo")];
const indice = document.getElementById("indice");
const botonMenu = document.getElementById("boton-menu");

// La guía del servidor es una sola página: el índice viene vacío, lo creo aquí
// y enseño los capítulos de uno en uno. Pone su nombre en el body (data-nombre-guia).
// Las demás tienen una página por capítulo, con el índice ya escrito en el HTML.
const NOMBRE_GUIA = document.body.dataset.nombreGuia;
const esDeUnaPagina = indice.children.length === 0;

if (esDeUnaPagina) {
  crearIndice();
  crearPaginadores();
} else {
  irAlCapituloNuevo();
  marcarApartado();
}
prepararBloquesCodigo();
prepararCapturas();

// En el móvil, el índice se abre y se cierra con el botón de arriba
botonMenu.addEventListener("click", () => {
  const estaAbierto = document.body.classList.contains("menu-abierto");
  abrirMenu(!estaAbierto);
});
indice.addEventListener("click", () => {
  abrirMenu(false);
});

// También se cierra al pulsar fuera o con la tecla Esc
document.addEventListener("click", (evento) => {
  if (!evento.target.closest(".lateral, #boton-menu")) {
    abrirMenu(false);
  }
});
document.addEventListener("keydown", (evento) => {
  if (evento.key === "Escape" && document.body.classList.contains("menu-abierto")) {
    abrirMenu(false);
    botonMenu.focus();
  }
});

if (esDeUnaPagina) {
  window.addEventListener("hashchange", mostrarCapitulo);
  document.addEventListener("beforematch", abrirDondeSeEncuentra);
  mostrarCapitulo();
}

// Antes cada guía era una sola página y los capítulos se abrían con #bucles, #tablas…
// Quien llegue con un enlace de aquellos va a la página nueva de ese capítulo.
function irAlCapituloNuevo() {
  const antiguo = location.hash.slice(1);
  if (!antiguo) {
    return;
  }
  const enlace = [...indice.querySelectorAll("a[data-antes]")].find((candidato) => candidato.dataset.antes.split(" ").includes(antiguo));
  if (enlace && enlace.pathname !== location.pathname) {
    location.replace(enlace.href);
  }
}

// Marca en el índice el apartado que se está leyendo
function marcarApartado() {
  const enlaces = [...indice.querySelectorAll(".indice__apartados a")];
  const apartados = enlaces.map((enlace) => document.getElementById(enlace.hash.slice(1)));

  function marcar() {
    // El último apartado que ya ha pasado del tercio de arriba de la pantalla
    const limite = window.innerHeight / 3;
    let actual = -1;
    apartados.forEach((apartado, i) => {
      if (apartado && apartado.getBoundingClientRect().top < limite) {
        actual = i;
      }
    });
    enlaces.forEach((enlace, i) => {
      if (i === actual) {
        enlace.setAttribute("aria-current", "true");
      } else {
        enlace.removeAttribute("aria-current");
      }
    });
  }

  window.addEventListener("scroll", marcar, { passive: true });
  marcar();
}

// Abre o cierra el índice en el móvil. aria-expanded le dice al lector de pantalla cómo está.
function abrirMenu(abierto) {
  document.body.classList.toggle("menu-abierto", abierto);
  botonMenu.setAttribute("aria-expanded", String(abierto));
}

// Crea el índice lateral a partir de los capítulos de la página
function crearIndice() {
  capitulos.forEach((capitulo, i) => {
    const elemento = document.createElement("li");
    const enlace = document.createElement("a");
    enlace.href = "#" + capitulo.id;

    const numero = document.createElement("span");
    numero.className = "numero";
    numero.textContent = String(i).padStart(2, "0");

    const titulo = document.createElement("span");
    titulo.textContent = capitulo.dataset.titulo;

    enlace.append(numero, titulo);
    elemento.append(enlace);
    indice.append(elemento);
  });
}

// Añade al final de cada capítulo los enlaces al anterior y al siguiente
function crearPaginadores() {
  capitulos.forEach((capitulo, i) => {
    const paginador = document.createElement("nav");
    paginador.className = "paginador";
    paginador.setAttribute("aria-label", "Capítulos anterior y siguiente");

    const anterior = capitulos[i - 1];
    const siguiente = capitulos[i + 1];

    // Si no hay anterior, un hueco vacío para que el siguiente quede a la derecha
    if (anterior) {
      paginador.append(crearEnlaceCapitulo(anterior, "← Anterior", ""));
    } else {
      paginador.append(document.createElement("span"));
    }
    if (siguiente) {
      paginador.append(crearEnlaceCapitulo(siguiente, "Siguiente →", "siguiente"));
    }

    capitulo.append(paginador);
  });
}

function crearEnlaceCapitulo(capitulo, texto, clase) {
  const enlace = document.createElement("a");
  enlace.href = "#" + capitulo.id;
  if (clase) {
    enlace.className = clase;
  }
  const pequeno = document.createElement("small");
  pequeno.textContent = texto;
  enlace.append(pequeno, capitulo.dataset.titulo);
  return enlace;
}

// Enseña solo el capítulo que pone en la dirección (#capitulo)
function mostrarCapitulo() {
  const id = location.hash.slice(1);
  let actual = capitulos.findIndex((capitulo) => capitulo.id === id);
  if (actual < 0) {
    actual = 0;
  }
  abrirCapitulo(actual);
  window.scrollTo(0, 0);
}

// Ctrl + F y los enlaces de Google que llevan a una frase también miran en los capítulos cerrados.
// Si la encuentran en uno, el navegador avisa con beforematch: lo abro y él baja hasta la frase.
function abrirDondeSeEncuentra(evento) {
  const actual = capitulos.indexOf(evento.target.closest(".capitulo"));
  if (actual >= 0) {
    abrirCapitulo(actual);
    // La dirección se cambia después: si no, el navegador se olvida de bajar
    setTimeout(() => {
      history.replaceState(null, "", "#" + capitulos[actual].id);
    }, 1000);
  }
}

// Abre un capítulo y cierra los demás
function abrirCapitulo(actual) {
  capitulos.forEach((capitulo, i) => {
    capitulo.classList.toggle("visible", i === actual);
    if (i === actual) {
      capitulo.removeAttribute("hidden");
    } else {
      capitulo.setAttribute("hidden", "until-found");
    }
  });

  indice.querySelectorAll("a").forEach((enlace, i) => {
    if (i === actual) {
      enlace.setAttribute("aria-current", "page");
    } else {
      enlace.removeAttribute("aria-current");
    }
  });

  const titulo = capitulos[actual].dataset.titulo;
  document.getElementById("titulo-movil").textContent = titulo;

  // En el inicio se deja el título del HTML; en los capítulos, el del capítulo
  if (actual === 0) {
    document.title = TITULO_PAGINA;
  } else {
    document.title = titulo + " · " + NOMBRE_GUIA;
  }
  abrirMenu(false);
}

// Pone un botón "Copiar" en cada bloque de código.
// Los de clase "salida" enseñan lo que sale por pantalla: esos no se copian.
function prepararBloquesCodigo() {
  document.querySelectorAll("pre:not(.salida)").forEach((bloque) => {
    const codigo = bloque.querySelector("code");
    const boton = document.createElement("button");
    boton.className = "boton-copiar";
    boton.type = "button";
    boton.textContent = "Copiar";

    boton.addEventListener("click", () => {
      // Si el navegador deja usar el portapapeles, lo copio directamente
      if (navigator.clipboard && navigator.clipboard.writeText) {
        navigator.clipboard.writeText(codigo.innerText).then(
          () => avisarCopiado(boton),
          () => seleccionarTexto(codigo, boton)
        );
      } else {
        seleccionarTexto(codigo, boton);
      }
    });

    bloque.append(boton);
  });
}

function avisarCopiado(boton) {
  boton.textContent = "¡Copiado!";
  setTimeout(() => {
    boton.textContent = "Copiar";
  }, 1500);
}

// Si no se puede copiar, dejo el texto seleccionado para copiarlo a mano
function seleccionarTexto(codigo, boton) {
  const rango = document.createRange();
  rango.selectNodeContents(codigo);
  const seleccion = getSelection();
  seleccion.removeAllRanges();
  seleccion.addRange(rango);
  boton.textContent = "Selecciona y copia";
}

// Las capturas se amplían al pulsarlas, con el ratón o con el teclado (Tab y luego Intro o espacio).
// Si una no carga, pongo un hueco que dice qué imagen falta.
function prepararCapturas() {
  document.querySelectorAll(".captura img").forEach((imagen) => {
    imagen.addEventListener("error", () => ponerHueco(imagen));
    if (imagen.complete && imagen.naturalWidth === 0) {
      ponerHueco(imagen);
    }
    // Para el teclado y los lectores de pantalla, cada captura es un botón
    imagen.tabIndex = 0;
    imagen.setAttribute("role", "button");
    imagen.setAttribute("aria-label", "Ampliar captura: " + imagen.alt);
    imagen.addEventListener("click", () => abrirVisor(imagen));
    imagen.addEventListener("keydown", (evento) => {
      if (evento.key === "Enter" || evento.key === " ") {
        // Sin esto, el espacio también bajaría la página
        evento.preventDefault();
        abrirVisor(imagen);
      }
    });
  });
}

function ponerHueco(imagen) {
  const hueco = document.createElement("div");
  hueco.className = "captura-falta";

  const aviso = document.createElement("b");
  aviso.textContent = "Aquí va una captura";
  const ruta = document.createElement("code");
  ruta.textContent = imagen.getAttribute("src");

  hueco.append(aviso, imagen.alt, document.createElement("br"), ruta);
  imagen.replaceWith(hueco);
}

// Enseña la captura en grande. Se cierra con un clic, con Esc o con el botón.
function abrirVisor(imagen) {
  const visor = document.createElement("div");
  visor.className = "visor";
  visor.setAttribute("role", "dialog");
  visor.setAttribute("aria-modal", "true");
  visor.setAttribute("aria-label", "Captura ampliada");

  const grande = document.createElement("img");
  grande.src = imagen.currentSrc || imagen.src;
  grande.alt = imagen.alt;

  const botonCerrar = document.createElement("button");
  botonCerrar.type = "button";
  botonCerrar.className = "visor__cerrar";
  botonCerrar.textContent = "Cerrar";
  visor.append(grande, botonCerrar);

  function usarTeclado(evento) {
    if (evento.key === "Escape") {
      cerrarVisor();
    } else if (evento.key === "Tab") {
      // El botón es lo único que se puede pulsar: el foco no sale de la captura
      evento.preventDefault();
    }
  }

  // Al cerrar, el foco vuelve a la captura en la que estabas
  function cerrarVisor() {
    visor.remove();
    document.removeEventListener("keydown", usarTeclado);
    imagen.focus({ preventScroll: true });
  }

  visor.addEventListener("click", cerrarVisor);
  document.addEventListener("keydown", usarTeclado);
  document.body.append(visor);
  botonCerrar.focus();
}
