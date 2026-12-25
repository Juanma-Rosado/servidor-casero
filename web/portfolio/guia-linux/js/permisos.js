// permisos.js: la calculadora de permisos de la guía de Linux.
// Las casillas, el número y las letras dicen lo mismo: al cambiar una cosa, cambian las otras dos.
//
// El número va también en la dirección de la página, detrás de la almohadilla: #640 abre esos permisos.

// Milisegundos sin escribir antes de calcular: con el número a medias saldría un error en cada tecla
const ESPERA_AL_ESCRIBIR = 300;

const QUIENES = ["Dueño", "Grupo", "Otros"];

// Lo que vale cada letra, en el orden en el que se escriben: r, w y x
const VALORES = [4, 2, 1];

// Las letras de cada cifra. La posición en la lista es la cifra: r-x está en la 5
const LETRAS = ["---", "--x", "-w-", "-wx", "r--", "r-x", "rw-", "rwx"];

// Lo que puede hacer cada uno, también del 0 al 7. Está probado con otro usuario en Ubuntu Server
const QUE_PUEDE = {
  fichero: [
    "Nada",
    "Ejecutarlo si es un programa. Un script no, porque no puede leerlo",
    "Cambiarlo, pero no leerlo",
    "Cambiarlo y ejecutarlo si es un programa, pero no leerlo",
    "Leerlo",
    "Leerlo y ejecutarlo",
    "Leerlo y cambiarlo",
    "Leerlo, cambiarlo y ejecutarlo"
  ],
  carpeta: [
    "Nada",
    "Entrar y abrir lo que sepa cómo se llama, pero no ver la lista",
    "Nada: sin la x, la w no sirve",
    "Entrar, crear y borrar, pero no ver la lista",
    "Ver los nombres, pero no entrar",
    "Entrar y ver lo que hay",
    "Ver los nombres, pero no entrar ni crear nada",
    "Entrar, ver lo que hay, crear y borrar"
  ]
};

const formulario = document.getElementById("permisos");
const casillaDelNumero = document.getElementById("per-numero");
const casillaDeLasLetras = document.getElementById("per-letras");
const selectorDelTipo = document.getElementById("per-tipo");
// Las nueve seguidas: tres del dueño, tres del grupo y tres de los otros
const casillas = [...formulario.querySelectorAll("input[type=checkbox]")];
const aviso = formulario.querySelector(".calculadora__error");
const resultado = document.getElementById("permisos-resultado");

// Las tres cifras que se están enseñando, por ejemplo [7, 5, 5]
let cifras = leerCasillas();

// 1. PASAR DE UNA FORMA A OTRA

// Las casillas marcadas → [7, 5, 5]
function leerCasillas() {
  return QUIENES.map((quien, fila) => {
    return VALORES.reduce((suma, valor, columna) => {
      return casillas[fila * 3 + columna].checked ? suma + valor : suma;
    }, 0);
  });
}

// "rwxr-xr-x" → [7, 5, 5]. Con un trío que no existe sale -1
function leerTrios(letras) {
  return [0, 3, 6].map((principio) => LETRAS.indexOf(letras.slice(principio, principio + 3)));
}

// [7, 5, 5] → "rwxr-xr-x"
function escribirLetras() {
  return cifras.map((cifra) => LETRAS[cifra]).join("");
}

// 5 → "4 + 1 = 5"
function escribirSuma(cifra) {
  const sumandos = VALORES.filter((valor, posicion) => LETRAS[cifra][posicion] !== "-");
  return sumandos.length > 1 ? sumandos.join(" + ") + " = " + cifra : String(cifra);
}

// La máscara es lo que le falta a cada cifra para llegar a 7
function escribirMascara() {
  return cifras.map((cifra) => 7 - cifra).join("");
}

// Ningún fichero nace con la x, que es la que hace que una cifra sea impar
function escribirFicheroNuevo() {
  return cifras.map((cifra) => cifra - cifra % 2).join("");
}

// 2. LO QUE ESTÁ MAL ESCRITO: el texto del error, o vacío si está bien

function buscarErrorEnElNumero(numero) {
  if (/[^0-7]/.test(numero)) {
    return "Solo puede tener cifras del 0 al 7.";
  }
  if (numero.length < 3) {
    return "Tienen que ser tres cifras. Con menos, Linux pone ceros delante.";
  }
  if (numero.length > 3 && !numero.startsWith("0")) {
    return "Con cuatro cifras, la primera es de los permisos especiales, que aquí no están.";
  }
  return "";
}

function buscarErrorEnLasLetras(letras) {
  if (/[st]/.test(letras)) {
    return "La s y la t son permisos especiales, que aquí no están.";
  }
  if (letras.length !== 9) {
    return "Tienen que ser nueve, como rwxr-xr-x. Donde falte un permiso va un guion.";
  }
  if (leerTrios(letras).includes(-1)) {
    return "En cada trío van en el orden rwx, con un guion donde falte alguna.";
  }
  return "";
}

// 3. LA PÁGINA

function crearCodigo(texto) {
  const codigo = document.createElement("code");
  codigo.textContent = texto;
  return codigo;
}

function crearFila(etiqueta, valores) {
  const fila = document.createElement("tr");

  valores.forEach((valor) => {
    const celda = document.createElement(etiqueta);
    // append vale para un texto y también para un elemento, como el <code> de las letras
    celda.append(valor);
    fila.append(celda);
  });
  return fila;
}

function pintarResultado() {
  const tipo = selectorDelTipo.value;
  const esCarpeta = tipo === "carpeta";
  const numero = cifras.join("");

  document.getElementById("per-resumen").replaceChildren(
    crearCodigo("chmod " + numero),
    esCarpeta ? " la deja en " : " lo deja en ",
    crearCodigo((esCarpeta ? "d" : "-") + escribirLetras()),
    "."
  );
  document.getElementById("per-tabla").replaceChildren(
    crearFila("th", ["Quién", "Letras", "Suma", "Qué puede hacer"]),
    ...cifras.map((cifra, fila) => {
      return crearFila("td", [QUIENES[fila], crearCodigo(LETRAS[cifra]), escribirSuma(cifra), QUE_PUEDE[tipo][cifra]]);
    })
  );
  document.getElementById("per-mascara").replaceChildren(
    "Con ",
    crearCodigo("umask " + escribirMascara()),
    " las carpetas nuevas salen con " + numero + " y los ficheros, con " + escribirFicheroNuevo() + "."
  );
}

// Pone lo mismo en todas partes, menos en la casilla en la que se está escribiendo
function pintarFormulario(dondeSeEscribe) {
  const letras = escribirLetras();

  casillas.forEach((casilla, posicion) => {
    casilla.checked = letras[posicion] !== "-";
  });
  if (dondeSeEscribe !== casillaDelNumero) {
    casillaDelNumero.value = cifras.join("");
  }
  if (dondeSeEscribe !== casillaDeLasLetras) {
    casillaDeLasLetras.value = letras;
  }
}

// Con un error se esconde el resultado, para que no se quede puesto el de antes
function avisar(error) {
  aviso.textContent = error;
  aviso.hidden = error === "";
  resultado.hidden = error !== "";
}

function mostrar(nuevasCifras, dondeSeEscribe) {
  cifras = nuevasCifras;
  avisar("");
  pintarFormulario(dondeSeEscribe);
  pintarResultado();
}

// El número se queda en la dirección, para poder compartirla
function guardarEnLaDireccion() {
  history.replaceState(null, "", "#" + cifras.join(""));
}

function calcularConElNumero() {
  const numero = casillaDelNumero.value.trim();
  const error = buscarErrorEnElNumero(numero);

  if (error !== "") {
    avisar(error);
    return;
  }
  // Un 0 delante no cambia nada: 0755 es 755
  mostrar([...numero.slice(-3)].map(Number), casillaDelNumero);
  guardarEnLaDireccion();
}

function calcularConLasLetras() {
  // Algunos teclados cambian dos guiones seguidos por una raya larga
  let letras = casillaDeLasLetras.value.trim().toLowerCase().replaceAll("\u2014", "--");
  const llevaTipo = letras.length === 10 && /^[-d]/.test(letras);

  // Al copiarlas de ls -l traen delante el tipo: - es un fichero y d, una carpeta
  if (llevaTipo) {
    selectorDelTipo.value = letras.startsWith("d") ? "carpeta" : "fichero";
    letras = letras.slice(1);
  }
  const error = buscarErrorEnLasLetras(letras);

  if (error !== "") {
    avisar(error);
    return;
  }
  mostrar(leerTrios(letras), casillaDeLasLetras);
  guardarEnLaDireccion();
}

function calcularConLasCasillas() {
  mostrar(leerCasillas());
  guardarEnLaDireccion();
}

// Los enlaces a un apartado también llevan almohadilla: solo cuenta si son tres cifras
function leerDeLaDireccion() {
  const numero = location.hash.slice(1);

  if (/^[0-7]{3}$/.test(numero)) {
    mostrar([...numero].map(Number));
    formulario.scrollIntoView();
  }
}

let espera;
function calcularAlAcabar(calcular) {
  clearTimeout(espera);
  espera = setTimeout(calcular, ESPERA_AL_ESCRIBIR);
}

casillaDelNumero.addEventListener("input", () => {
  calcularAlAcabar(calcularConElNumero);
});
casillaDeLasLetras.addEventListener("input", () => {
  calcularAlAcabar(calcularConLasLetras);
});
casillas.forEach((casilla) => {
  casilla.addEventListener("change", calcularConLasCasillas);
});
selectorDelTipo.addEventListener("change", () => {
  mostrar(cifras);
});

// Al pulsar Intro no hay que mandar nada: el resultado ya está puesto
formulario.addEventListener("submit", (evento) => {
  evento.preventDefault();
});

window.addEventListener("hashchange", leerDeLaDireccion);
mostrar(cifras);
leerDeLaDireccion();
