// figuras.js: dibuja las figuras con asteriscos de la guía de Python y dice qué lleva cada fila.

const MAX_ALTURA = 15;

const formulario = document.getElementById("figuras");
const casillaDeLaFigura = document.getElementById("fig-figura");
const casillaDeLaAltura = document.getElementById("fig-altura");
const aviso = formulario.querySelector(".calculadora__error");
const dibujo = document.getElementById("fig-dibujo");
const tabla = document.getElementById("fig-tabla");

// 1. LAS FIGURAS

// Llama a una función con cada número, de uno en uno y hacia arriba o hacia abajo
function contar(inicio, final, funcion) {
  const paso = inicio <= final ? 1 : -1;
  const resultado = [];

  for (let numero = inicio; numero !== final + paso; numero += paso) {
    resultado.push(funcion(numero));
  }
  return resultado;
}

function crearFila(espacios, asteriscos) {
  return { espacios: espacios, asteriscos: asteriscos };
}

// La fila de una pirámide: las mismas cuentas que en piramide.py
function filaDePiramide(altura) {
  return (fila) => crearFila(altura - fila, 2 * fila - 1);
}

const FIGURAS = {
  triangulo: (altura) => contar(1, altura, (fila) => crearFila(0, fila)),
  triangulo_invertido: (altura) => contar(altura, 1, (fila) => crearFila(0, fila)),
  triangulo_derecha: (altura) => contar(1, altura, (fila) => crearFila(altura - fila, fila)),
  piramide: (altura) => contar(1, altura, filaDePiramide(altura)),
  piramide_invertida: (altura) => contar(altura, 1, filaDePiramide(altura)),
  rombo: (altura) => {
    const mitadDeAbajo = altura > 1 ? contar(altura - 1, 1, filaDePiramide(altura)) : [];
    return contar(1, altura, filaDePiramide(altura)).concat(mitadDeAbajo);
  },
  // El tronco son dos filas debajo de la punta
  arbol: (altura) => contar(1, altura, filaDePiramide(altura)).concat(contar(1, 2, () => crearFila(altura - 1, 1)))
};

function escribirFigura(filas) {
  return filas.map((fila) => " ".repeat(fila.espacios) + "*".repeat(fila.asteriscos)).join("\n");
}

// 2. LA PÁGINA

function crearFilaDeTabla(etiqueta, valores) {
  const filaDeTabla = document.createElement("tr");

  valores.forEach((valor) => {
    const celda = document.createElement(etiqueta);
    celda.textContent = valor;
    filaDeTabla.append(celda);
  });
  return filaDeTabla;
}

function dibujar() {
  const altura = Number(casillaDeLaAltura.value);
  const estaBien = Number.isInteger(altura) && altura >= 1 && altura <= MAX_ALTURA;

  aviso.textContent = estaBien ? "" : "La altura tiene que ser un número entero del 1 al " + MAX_ALTURA + ".";
  aviso.hidden = estaBien;
  dibujo.hidden = !estaBien;
  tabla.hidden = !estaBien;
  if (!estaBien) {
    return;
  }
  const filas = FIGURAS[casillaDeLaFigura.value](altura);
  const nombre = casillaDeLaFigura.selectedOptions[0].textContent;

  dibujo.firstElementChild.textContent = escribirFigura(filas);
  dibujo.setAttribute("aria-label", nombre + " de altura " + altura);
  tabla.replaceChildren(
    crearFilaDeTabla("th", ["Fila", "Espacios", "Asteriscos"]),
    ...filas.map((fila, posicion) => crearFilaDeTabla("td", [posicion + 1, fila.espacios, fila.asteriscos]))
  );
}

formulario.addEventListener("input", dibujar);

// Al pulsar Intro no hay que mandar nada: el dibujo ya está puesto
formulario.addEventListener("submit", (evento) => {
  evento.preventDefault();
});

dibujar();
