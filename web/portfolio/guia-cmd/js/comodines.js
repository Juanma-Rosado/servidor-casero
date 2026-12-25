// comodines.js: el probador de comodines de la guía de CMD.
// Dice qué ficheros de una lista salen con un patrón, con las mismas reglas que dir en Windows.
//
// El patrón va también en la dirección de la página, detrás de la almohadilla: #?1* abre ese patrón.

// Milisegundos sin escribir antes de calcular
const ESPERA_AL_ESCRIBIR = 300;

// Windows no deja usar estos caracteres en un nombre
const PROHIBIDOS = /[\\/:"<>|]/;

const formulario = document.getElementById("probador");
const casillaDelPatron = document.getElementById("pro-patron");
const casillaDeLosNombres = document.getElementById("pro-nombres");
const aviso = formulario.querySelector(".calculadora__error");
const resultado = document.getElementById("probador-resultado");

// 1. LAS REGLAS

// Antes de buscar, Windows cambia algunos signos del patrón por otros más concretos:
//  - ? vale por una letra o, si el nombre o la extensión se han acabado, por ninguna.
//  - Un punto seguido de un comodín vale también si el nombre no tiene más puntos.
//  - Un * seguido de un punto llega hasta el último punto del nombre.
// Devuelve una lista con lo que pide cada posición
function traducirPatron(patron) {
  const acabaEnPunto = patron.endsWith(".");
  const sinPuntoFinal = patron.replace(/\.+$/, "");
  const letras = [...sinPuntoFinal];

  // *.* son todos, aunque el nombre no lleve ningún punto
  if (sinPuntoFinal === "*.*") {
    return ["cualquiera"];
  }

  return letras.map((letra, posicion) => {
    const siguiente = letras[posicion + 1];

    if (letra === "?") {
      return "una";
    }
    if (letra === "*") {
      const hastaElPunto = siguiente === "." || (siguiente === undefined && acabaEnPunto);
      return hastaElPunto ? "hasta el punto" : "cualquiera";
    }
    if (letra === "." && (siguiente === "?" || siguiente === "*")) {
      return "punto o final";
    }
    return letra;
  });
}

// A qué letras del nombre se puede llegar desde las que ya hay, con un signo más del patrón
function avanzar(pide, nombre, posiciones) {
  const siguientes = new Set();
  const ultimoPunto = nombre.lastIndexOf(".");

  // El * puede llegar a cualquier letra desde donde está hasta el final que se le diga
  const llegarHasta = (posicion, final) => {
    for (let destino = posicion; destino <= final; destino++) {
      siguientes.add(destino);
    }
  };

  posiciones.forEach((posicion) => {
    const letra = nombre[posicion];
    const seHaAcabado = posicion === nombre.length;

    if (pide === "cualquiera") {
      llegarHasta(posicion, nombre.length);
    } else if (pide === "hasta el punto") {
      llegarHasta(posicion, posicion <= ultimoPunto ? ultimoPunto : nombre.length);
    } else if (pide === "una") {
      siguientes.add(seHaAcabado || letra === "." ? posicion : posicion + 1);
    } else if (pide === "punto o final" && seHaAcabado) {
      siguientes.add(posicion);
    } else if (letra === (pide === "punto o final" ? "." : pide)) {
      siguientes.add(posicion + 1);
    }
  });
  return siguientes;
}

// Un nombre sale si, al acabar el patrón, se ha llegado justo a su final
function coincide(patron, nombre) {
  const enMinusculas = nombre.toLowerCase();
  let posiciones = new Set([0]);

  traducirPatron(patron.toLowerCase()).forEach((pide) => {
    posiciones = avanzar(pide, enMinusculas, posiciones);
  });
  return posiciones.has(enMinusculas.length);
}

// 2. LA PÁGINA

function leerNombres() {
  return casillaDeLosNombres.value.split("\n").map((nombre) => nombre.trim()).filter((nombre) => nombre !== "");
}

// El texto del error, o vacío si está todo bien
function buscarError(patron, nombres) {
  if (patron === "") {
    return "Escribe un patrón, por ejemplo *.txt.";
  }
  if (PROHIBIDOS.test(patron)) {
    return "El patrón no puede llevar rutas ni estos signos: \\ / : \" < > |";
  }
  if (nombres.length === 0) {
    return "Escribe algún fichero en la lista.";
  }
  return "";
}

function crearFila(etiqueta, valores, clase) {
  const fila = document.createElement("tr");

  if (clase) {
    fila.className = clase;
  }
  valores.forEach((valor) => {
    const celda = document.createElement(etiqueta);
    celda.textContent = valor;
    fila.append(celda);
  });
  return fila;
}

function probar() {
  const patron = casillaDelPatron.value.trim();
  const nombres = leerNombres();
  const error = buscarError(patron, nombres);

  aviso.textContent = error;
  aviso.hidden = error === "";
  resultado.hidden = error !== "";
  if (error !== "") {
    return;
  }
  const salen = nombres.filter((nombre) => coincide(patron, nombre));

  document.getElementById("pro-resumen").textContent = salen.length === 0
    ? "No sale ninguno."
    : (salen.length === 1 ? "Sale 1 de " : "Salen " + salen.length + " de ") + nombres.length + ".";
  document.getElementById("pro-tabla").replaceChildren(
    crearFila("th", ["Fichero", "¿Sale?"]),
    ...nombres.map((nombre) => {
      return salen.includes(nombre) ? crearFila("td", [nombre, "Sí"], "sale") : crearFila("td", [nombre, "No"]);
    })
  );
}

// El patrón se queda en la dirección, para poder compartirla
function guardarEnLaDireccion() {
  history.replaceState(null, "", "#" + encodeURIComponent(casillaDelPatron.value.trim()));
}

// Los enlaces a un apartado también llevan almohadilla: solo es un patrón si tiene algún comodín
function leerDeLaDireccion() {
  let patron = "";

  try {
    patron = decodeURIComponent(location.hash.slice(1));
  } catch (error) {
    // La dirección está mal escrita: se queda el patrón que había
    return;
  }
  if (/[*?]/.test(patron)) {
    casillaDelPatron.value = patron;
    probar();
    formulario.scrollIntoView();
  }
}

let espera;
formulario.addEventListener("input", () => {
  clearTimeout(espera);
  espera = setTimeout(() => {
    probar();
    guardarEnLaDireccion();
  }, ESPERA_AL_ESCRIBIR);
});

// Al pulsar Intro no hay que mandar nada: el resultado ya está puesto
formulario.addEventListener("submit", (evento) => {
  evento.preventDefault();
});

window.addEventListener("hashchange", leerDeLaDireccion);
probar();
leerDeLaDireccion();
