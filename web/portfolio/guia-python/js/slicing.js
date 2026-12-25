// slicing.js: el visor de slicing de la guía de Python.
// Marca las letras que coge texto[inicio:fin:paso], con las mismas reglas que Python.

const formulario = document.getElementById("visor");
const casillas = formulario.elements;
const aviso = formulario.querySelector(".calculadora__error");
const resultado = document.getElementById("vis-resultado");

// 1. LAS CUENTAS

// Una posición negativa se cuenta desde el final. Si se sale, se queda en el límite
function ajustar(posicion, largo, minimo, maximo) {
  const desdeElPrincipio = posicion < 0 ? posicion + largo : posicion;
  return Math.min(Math.max(desdeElPrincipio, minimo), maximo);
}

// Las posiciones que se cogen, en orden. inicio y fin son null si están vacíos
function calcularPosiciones(largo, inicio, fin, paso) {
  const haciaDelante = paso > 0;
  const minimo = haciaDelante ? 0 : -1;
  const maximo = haciaDelante ? largo : largo - 1;
  const primera = inicio === null ? (haciaDelante ? minimo : maximo) : ajustar(inicio, largo, minimo, maximo);
  const limite = fin === null ? (haciaDelante ? maximo : minimo) : ajustar(fin, largo, minimo, maximo);
  const posiciones = [];

  for (let posicion = primera; haciaDelante ? posicion < limite : posicion > limite; posicion += paso) {
    posiciones.push(posicion);
  }
  return posiciones;
}

// 2. LOS TEXTOS

// Python pone comillas simples, menos cuando el texto ya lleva una
function ponerComillas(texto) {
  const comilla = texto.includes("'") && !texto.includes('"') ? '"' : "'";
  const escapado = texto.replaceAll("\\", "\\\\");
  return comilla + (comilla === "'" ? escapado.replaceAll("'", "\\'") : escapado) + comilla;
}

function escribirExpresion(inicio, fin, paso) {
  return "texto[" + inicio + ":" + fin + (paso === "" ? "" : ":" + paso) + "]";
}

function escribirOrden(posiciones) {
  if (posiciones.length === 0) {
    return "No coge ninguna letra.";
  }
  if (posiciones.length === 1) {
    return "Coge solo la posición " + posiciones[0] + ".";
  }
  return "Coge las posiciones " + posiciones.slice(0, -1).join(", ") + " y " + posiciones[posiciones.length - 1] + ".";
}

// 3. LA PÁGINA

// El número que hay en una casilla, null si está vacía o NaN si no es un entero
function leerNumero(texto) {
  if (texto === "") {
    return null;
  }
  return /^-?\d+$/.test(texto) ? Number(texto) : NaN;
}

function buscarError(inicio, fin, paso) {
  if ([inicio, fin, paso].some(Number.isNaN)) {
    return "Inicio, fin y paso tienen que ser números enteros o estar vacíos.";
  }
  return paso === 0 ? "El paso no puede ser 0. Python daría un ValueError." : "";
}

function crearFila(titulo, valores, seCoge) {
  const fila = document.createElement("tr");
  const cabecera = document.createElement("th");

  cabecera.textContent = titulo;
  fila.append(cabecera);
  valores.forEach((valor, posicion) => {
    const celda = document.createElement("td");
    celda.textContent = valor;
    if (seCoge(posicion)) {
      celda.className = "coge";
    }
    fila.append(celda);
  });
  return fila;
}

function mostrar() {
  const letras = [...casillas.texto.value];
  const textos = [casillas.inicio, casillas.fin, casillas.paso].map((casilla) => casilla.value.trim());
  const [inicio, fin, paso] = textos.map(leerNumero);
  const error = buscarError(inicio, fin, paso);

  aviso.textContent = error;
  aviso.hidden = error === "";
  resultado.hidden = error !== "";
  if (error !== "") {
    return;
  }
  const posiciones = calcularPosiciones(letras.length, inicio, fin, paso === null ? 1 : paso);
  const trozo = posiciones.map((posicion) => letras[posicion]).join("");
  const ninguna = () => false;

  document.getElementById("vis-codigo").textContent = escribirExpresion(...textos) + "  →  " + ponerComillas(trozo);
  document.getElementById("vis-orden").textContent = escribirOrden(posiciones);
  document.getElementById("vis-tabla").replaceChildren(
    crearFila("Desde el principio", letras.map((letra, posicion) => posicion), ninguna),
    crearFila("Letra", letras, (posicion) => posiciones.includes(posicion)),
    crearFila("Desde el final", letras.map((letra, posicion) => "−" + (letras.length - posicion)), ninguna)
  );
}

formulario.addEventListener("input", mostrar);

// Al pulsar Intro no hay que mandar nada: el resultado ya está puesto
formulario.addEventListener("submit", (evento) => {
  evento.preventDefault();
});

mostrar();
