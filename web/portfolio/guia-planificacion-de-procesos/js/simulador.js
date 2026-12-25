// simulador.js: el simulador de la guía de planificación de procesos.
// Calcula quién está en la CPU en cada ciclo y lo enseña en una cuadrícula, paso a paso
// y con las cuentas de retorno y espera.
//
// Los datos van también en la dirección de la página, detrás de la almohadilla. Así se puede
// guardar un ejercicio o mandárselo a alguien. Por ejemplo, #rr-2:0,5,3;1,3,1 es
// Round Robin con quantum 2 y dos procesos, cada uno con su llegada, sus ciclos y su prioridad.

const NOMBRES = "ABCDEFGH";

// Milisegundos sin escribir antes de calcular: con un número a medias saldría un error en cada tecla
const ESPERA_AL_ESCRIBIR = 300;

// Con números más grandes la cuadrícula no hay quien la lea
const LIMITES = {
  llegada: { nombre: "la llegada", minimo: 0, maximo: 50 },
  ciclos: { nombre: "los ciclos", minimo: 1, maximo: 30 },
  prioridad: { nombre: "la prioridad", minimo: 1, maximo: 9 },
  quantum: { nombre: "el quantum", minimo: 1, maximo: 30 }
};

const NOMBRES_DE_ALGORITMOS = {
  fifo: "FIFO",
  rr: "Round Robin",
  prioridades: "Por prioridades",
  srt: "SRT"
};

const formulario = document.getElementById("simulador");
const tablaDeProcesos = document.getElementById("sim-procesos");
const resultado = document.getElementById("simulador-resultado");

// 1. CUENTAS

// De los que esperan, el que tiene que entrar en la CPU
function elegirSiguiente(cola, algoritmo) {
  const datoQueManda = { prioridades: "prioridad", srt: "quedan" }[algoritmo];

  if (datoQueManda === undefined) {
    return cola[0];
  }
  // Si empatan, el que llegó antes. Si llegaron a la vez, el que va antes en la tabla
  return [...cola].sort((uno, otro) => {
    return uno[datoQueManda] - otro[datoQueManda]
      || uno.llegada - otro.llegada
      || uno.nombre.localeCompare(otro.nombre);
  })[0];
}

// Dice si el que está en la CPU la tiene que soltar sin haber terminado
function tieneQueSalir(actual, esperando, ciclosSeguidos, opciones) {
  if (opciones.algoritmo === "rr") {
    return ciclosSeguidos === opciones.quantum;
  }
  if (opciones.algoritmo === "fifo" || !opciones.seQuitaLaCpu) {
    return false;
  }
  const dato = opciones.algoritmo === "srt" ? "quedan" : "prioridad";
  return esperando.some((proceso) => proceso[dato] < actual[dato]);
}

// La regla de clase: los que ya esperaban, el que llega y el último el que sale
function ponerEnCola(cola, llegan, sale, opciones) {
  const elQueSale = sale === null ? [] : [sale];

  if (opciones.algoritmo === "rr" && opciones.vaAntesElQueSale) {
    return [...cola, ...elQueSale, ...llegan];
  }
  return [...cola, ...llegan, ...elQueSale];
}

// Va ciclo a ciclo. Devuelve quién está en la CPU en cada uno (null si está parada)
// y lo que pasa en cada instante en el que cambia algo
function planificar(datos, opciones) {
  const procesos = datos.map((proceso) => ({ ...proceso, quedan: proceso.ciclos }));
  const secuencia = [];
  const pasos = [];
  let cola = [];
  let actual = null;
  let ciclosSeguidos = 0;
  let faltaAlguno = true;

  while (faltaAlguno) {
    const instante = secuencia.length;
    const llegan = procesos.filter((proceso) => proceso.llegada === instante);
    let termina = null;
    let sale = null;
    let entra = null;

    if (actual !== null && actual.quedan === 0) {
      termina = actual;
      actual = null;
    } else if (actual !== null && tieneQueSalir(actual, [...cola, ...llegan], ciclosSeguidos, opciones)) {
      sale = actual;
      actual = null;
    }
    cola = ponerEnCola(cola, llegan, sale, opciones);

    if (actual === null && cola.length > 0) {
      entra = elegirSiguiente(cola, opciones.algoritmo);
      actual = entra;
      ciclosSeguidos = 0;
      cola = cola.filter((proceso) => proceso !== entra);
    }
    if (llegan.length > 0 || termina || sale || entra) {
      pasos.push({
        instante: instante,
        llegan: llegan,
        termina: termina,
        sale: sale,
        entra: entra,
        actual: actual,
        // Copio los números de ahora, porque lo que les queda va cambiando
        cola: cola.map((proceso) => ({ ...proceso })),
        quedanAlQueSale: sale === null ? 0 : sale.quedan
      });
    }
    faltaAlguno = procesos.some((proceso) => proceso.quedan > 0);
    if (faltaAlguno) {
      secuencia.push(actual === null ? null : actual.nombre);
    }
    if (actual !== null) {
      actual.quedan--;
      ciclosSeguidos++;
    }
  }
  return { secuencia: secuencia, pasos: pasos };
}

function calcularCuentas(procesos, secuencia) {
  return procesos.map((proceso) => {
    const fin = secuencia.lastIndexOf(proceso.nombre) + 1;
    const retorno = fin - proceso.llegada;
    return { ...proceso, fin: fin, retorno: retorno, espera: retorno - proceso.ciclos };
  });
}

function calcularMedia(cuentas, dato) {
  return cuentas.reduce((total, fila) => total + fila[dato], 0) / cuentas.length;
}

// Las veces que la CPU pasa de un proceso a otro
function contarCambios(secuencia) {
  const sinHuecos = secuencia.filter((nombre) => nombre !== null);
  return sinHuecos.filter((nombre, ciclo) => ciclo > 0 && nombre !== sinHuecos[ciclo - 1]).length;
}

// 2. PINTAR LOS RESULTADOS

// 5.5 → "5,5", con dos decimales como mucho
function escribirNumero(numero) {
  return numero.toLocaleString("es-ES", { maximumFractionDigits: 2 });
}

function crearCelda(etiqueta, contenido, clase) {
  const celda = document.createElement(etiqueta);

  celda.textContent = contenido;
  if (clase) {
    celda.className = clase;
  }
  return celda;
}

function crearFila(etiqueta, valores) {
  const fila = document.createElement("tr");

  fila.append(...valores.map((valor) => crearCelda(etiqueta, valor)));
  return fila;
}

function rellenarTabla(identificador, cabeceras, filas) {
  document.getElementById(identificador).replaceChildren(
    crearFila("th", cabeceras),
    ...filas.map((valores) => crearFila("td", valores))
  );
}

// Una fila por proceso y una columna por ciclo. Los números van en las líneas:
// cada columna lleva el instante en el que empieza, y hay una más para el último
function pintarCuadricula(cuentas, secuencia) {
  const numeros = document.createElement("tr");
  const filaDeLaCpu = document.createElement("tr");

  numeros.append(crearCelda("td", ""));
  for (let instante = 0; instante <= secuencia.length; instante++) {
    numeros.append(crearCelda("th", instante));
  }
  const filas = cuentas.map((proceso) => {
    const fila = document.createElement("tr");
    fila.append(crearCelda("th", proceso.nombre));
    secuencia.forEach((enLaCpu, ciclo) => {
      if (enLaCpu === proceso.nombre) {
        fila.append(crearCelda("td", proceso.nombre, "en-cpu"));
      } else if (ciclo >= proceso.llegada && ciclo < proceso.fin) {
        fila.append(crearCelda("td", "·", "espera"));
      } else {
        fila.append(crearCelda("td", ""));
      }
    });
    return fila;
  });

  filaDeLaCpu.className = "fila-cpu";
  filaDeLaCpu.append(crearCelda("th", "CPU"));
  filaDeLaCpu.append(...secuencia.map((nombre) => crearCelda("td", nombre === null ? "–" : nombre)));
  document.getElementById("sim-cuadricula").replaceChildren(numeros, ...filas, filaDeLaCpu);
}

// ["A", "B", "C"] → "A, B y C"
function juntarNombres(procesos) {
  const nombres = procesos.map((proceso) => proceso.nombre);
  const ultimo = nombres.pop();
  return nombres.length === 0 ? ultimo : nombres.join(", ") + " y " + ultimo;
}

// Explica con palabras lo que ha pasado en un instante
function contarPaso(paso, opciones) {
  const frases = [];

  if (paso.llegan.length > 0) {
    frases.push((paso.llegan.length === 1 ? "Llega " : "Llegan ") + juntarNombres(paso.llegan) + ".");
  }
  if (paso.termina !== null) {
    frases.push("Termina " + paso.termina.nombre + ".");
  }
  if (paso.sale !== null && paso.sale === paso.entra) {
    frases.push(paso.sale.nombre + " gasta su quantum y sigue, porque no espera nadie.");
  } else if (paso.sale !== null && opciones.algoritmo === "rr") {
    const cuantos = paso.quedanAlQueSale === 1 ? "Le queda 1 ciclo." : "Le quedan " + paso.quedanAlQueSale + " ciclos.";
    frases.push(paso.sale.nombre + " gasta su quantum. " + cuantos);
  } else if (paso.sale !== null) {
    frases.push(paso.entra.nombre + " le quita la CPU a " + paso.sale.nombre + ".");
  }
  return frases.join(" ");
}

// "C, B". En prioridades y SRT lleva al lado el número que decide quién entra
function escribirCola(cola, algoritmo) {
  const dato = { prioridades: "prioridad", srt: "quedan" }[algoritmo];

  if (cola.length === 0) {
    return "Nadie";
  }
  return cola.map((proceso) => proceso.nombre + (dato ? " (" + proceso[dato] + ")" : "")).join(", ");
}

function pintarPasos(pasos, opciones) {
  const cabecera = {
    prioridades: "Esperan (prioridad)",
    srt: "Esperan (lo que les queda)"
  }[opciones.algoritmo] || "Cola";

  rellenarTabla("sim-pasos", ["Instante", "Qué pasa", "En la CPU", cabecera], pasos.map((paso) => [
    paso.instante,
    contarPaso(paso, opciones),
    paso.actual === null ? "Nadie" : paso.actual.nombre,
    escribirCola(paso.cola, opciones.algoritmo)
  ]));
}

function pintarCuentas(cuentas) {
  const filas = cuentas.map((fila) => [
    fila.nombre, fila.llegada, fila.ciclos, fila.fin, fila.retorno, fila.espera
  ]);

  filas.push([
    "Media", "", "", "",
    escribirNumero(calcularMedia(cuentas, "retorno")),
    escribirNumero(calcularMedia(cuentas, "espera"))
  ]);
  rellenarTabla("sim-cuentas", ["Proceso", "Llegada", "Ciclos", "Fin", "Retorno", "Espera"], filas);
}

// Lo que hay que saber del algoritmo además de su nombre
function escribirDetalle(algoritmo, opciones) {
  if (algoritmo === "rr") {
    return " (quantum " + opciones.quantum + ")";
  }
  if (algoritmo !== "fifo" && !opciones.seQuitaLaCpu) {
    return " (sin quitar la CPU)";
  }
  return "";
}

// Los mismos procesos con los cuatro algoritmos
function pintarComparacion(procesos, opciones) {
  const filas = Object.keys(NOMBRES_DE_ALGORITMOS).map((algoritmo) => {
    const secuencia = planificar(procesos, { ...opciones, algoritmo: algoritmo }).secuencia;
    const cuentas = calcularCuentas(procesos, secuencia);
    return [
      NOMBRES_DE_ALGORITMOS[algoritmo] + escribirDetalle(algoritmo, opciones),
      escribirNumero(calcularMedia(cuentas, "retorno")),
      escribirNumero(calcularMedia(cuentas, "espera")),
      contarCambios(secuencia)
    ];
  });

  rellenarTabla("sim-comparacion", ["Algoritmo", "Retorno medio", "Espera media", "Cambios de proceso"], filas);
}

// 3. EL FORMULARIO

function mostrarError(mensaje) {
  const aviso = formulario.querySelector(".calculadora__error");

  aviso.textContent = mensaje;
  aviso.hidden = mensaje === "";
  // Con un error se esconden los resultados, porque serían los de antes
  resultado.hidden = mensaje !== "";
}

function buscarFilas() {
  return [...tablaDeProcesos.querySelectorAll("tr")].slice(1);
}

// Lee un número de una casilla. Si no vale, lanza un error con lo que hay que corregir
function leerNumero(casilla, dato, deQuien) {
  const numero = Number(casilla.value);
  const limite = LIMITES[dato];

  if (casilla.value.trim() === "" || !Number.isInteger(numero) || numero < limite.minimo || numero > limite.maximo) {
    throw new RangeError("Revisa " + limite.nombre + deQuien + ": tiene que ser un número del "
      + limite.minimo + " al " + limite.maximo + ".");
  }
  return numero;
}

function leerProcesos() {
  return buscarFilas().map((fila, posicion) => {
    const nombre = NOMBRES[posicion];
    const proceso = { nombre: nombre };

    for (const casilla of fila.querySelectorAll("input")) {
      proceso[casilla.name] = leerNumero(casilla, casilla.name, " de " + nombre);
    }
    return proceso;
  });
}

function leerOpciones() {
  const campos = formulario.elements;
  const algoritmo = campos.algoritmo.value;

  return {
    algoritmo: algoritmo,
    // Si no es Round Robin el quantum está escondido, y no hay que quejarse de él
    quantum: algoritmo === "rr" ? leerNumero(campos.quantum, "quantum", "") : Number(campos.quantum.value) || 1,
    vaAntesElQueSale: campos.empate.value === "sale",
    seQuitaLaCpu: campos.quitar.value === "si"
  };
}

// Cada fila lleva su letra, también en las etiquetas que leen los lectores de pantalla
function ponerNombres() {
  const filas = buscarFilas();

  filas.forEach((fila, posicion) => {
    const nombre = NOMBRES[posicion];
    fila.cells[0].textContent = nombre;
    for (const casilla of fila.querySelectorAll("input")) {
      const dato = casilla.name[0].toUpperCase() + casilla.name.slice(1);
      casilla.setAttribute("aria-label", dato + " de " + nombre);
    }
    const boton = fila.querySelector("button");
    boton.setAttribute("aria-label", "Quitar el proceso " + nombre);
    // Siempre tiene que quedar uno
    boton.disabled = filas.length === 1;
  });
  document.getElementById("sim-anadir").disabled = filas.length === NOMBRES.length;
}

// valores lleva la llegada, los ciclos y la prioridad, en el orden de las casillas
function rellenarFila(fila, valores) {
  fila.querySelectorAll("input").forEach((casilla, posicion) => {
    casilla.value = valores[posicion];
  });
}

// La fila nueva es una copia de la última: solo hay que cambiar los números
function anadirFila(valores) {
  const ultima = buscarFilas().at(-1);
  const nueva = ultima.cloneNode(true);

  rellenarFila(nueva, valores);
  ultima.after(nueva);
  ponerNombres();
}

// Cambia todos los procesos de la tabla por otros
function ponerProcesos(procesos) {
  const [primera, ...resto] = buscarFilas();

  resto.forEach((fila) => {
    fila.remove();
  });
  rellenarFila(primera, procesos[0]);
  ponerNombres();
  procesos.slice(1).forEach((proceso) => {
    anadirFila(proceso);
  });
}

// Enseña solo las opciones del algoritmo elegido
function mostrarOpciones() {
  const algoritmo = formulario.elements.algoritmo.value;

  for (const campo of formulario.querySelectorAll("[data-solo]")) {
    campo.hidden = !campo.dataset.solo.split(" ").includes(algoritmo);
  }
}

// 4. LA DIRECCIÓN DE LA PÁGINA

// Round Robin con quantum 2 → "rr-2". Si va antes el que sale, "rr-2-sale"
function escribirAlgoritmo(opciones) {
  if (opciones.algoritmo === "rr") {
    return "rr-" + opciones.quantum + (opciones.vaAntesElQueSale ? "-sale" : "");
  }
  if (opciones.algoritmo === "fifo" || opciones.seQuitaLaCpu) {
    return opciones.algoritmo;
  }
  return opciones.algoritmo + "-no";
}

function guardarEnLaDireccion(procesos, opciones) {
  const datos = procesos.map((proceso) => [proceso.llegada, proceso.ciclos, proceso.prioridad].join(","));
  history.replaceState(null, "", "#" + escribirAlgoritmo(opciones) + ":" + datos.join(";"));
}

// Rellena el formulario con los datos de la dirección. Si no lleva o están mal, lo deja como está
function leerDeLaDireccion() {
  const partes = decodeURIComponent(location.hash).match(/^#(fifo|rr|prioridades|srt)(?:-(\d+))?(-sale|-no)?:([\d,;]+)$/);

  if (partes === null) {
    return;
  }
  const [, algoritmo, quantum, regla, datos] = partes;
  const procesos = datos.split(";").slice(0, NOMBRES.length).map((proceso) => proceso.split(","));

  if (procesos.some((proceso) => proceso.length !== 3)) {
    return;
  }
  formulario.elements.algoritmo.value = algoritmo;
  formulario.elements.quantum.value = quantum || formulario.elements.quantum.value;
  formulario.elements.empate.value = regla === "-sale" ? "sale" : "llega";
  formulario.elements.quitar.value = regla === "-no" ? "no" : "si";
  ponerProcesos(procesos);
}

// 5. TODO JUNTO

function simular() {
  mostrarOpciones();
  try {
    const procesos = leerProcesos();
    const opciones = leerOpciones();
    const { secuencia, pasos } = planificar(procesos, opciones);
    const cuentas = calcularCuentas(procesos, secuencia);

    mostrarError("");
    pintarCuadricula(cuentas, secuencia);
    pintarPasos(pasos, opciones);
    pintarCuentas(cuentas);
    pintarComparacion(procesos, opciones);
    document.getElementById("sim-resumen").textContent = "Espera media: "
      + escribirNumero(calcularMedia(cuentas, "espera")) + " ciclos. Retorno medio: "
      + escribirNumero(calcularMedia(cuentas, "retorno")) + " ciclos.";
    return { procesos: procesos, opciones: opciones };
  } catch (error) {
    if (!(error instanceof RangeError)) {
      throw error;
    }
    mostrarError(error.message);
    return null;
  }
}

// Al cambiar algo, además de calcular hay que guardar los datos en la dirección
function simularYGuardar() {
  const datos = simular();

  if (datos !== null) {
    guardarEnLaDireccion(datos.procesos, datos.opciones);
  }
}

// Copia la dirección y lo dice en el propio botón durante dos segundos
function copiarEnlace(boton) {
  const textoDelBoton = boton.textContent;

  simularYGuardar();
  navigator.clipboard.writeText(location.href).then(() => {
    boton.textContent = "Copiado";
  }).catch(() => {
    boton.textContent = "Cópialo de la barra de direcciones";
  }).finally(() => {
    setTimeout(() => {
      boton.textContent = textoDelBoton;
    }, 2000);
  });
}

let espera;
formulario.addEventListener("input", () => {
  clearTimeout(espera);
  espera = setTimeout(simularYGuardar, ESPERA_AL_ESCRIBIR);
});

// Al pulsar Intro no hay que mandar nada: el resultado ya está puesto
formulario.addEventListener("submit", (evento) => {
  evento.preventDefault();
});

document.getElementById("sim-anadir").addEventListener("click", () => {
  const ultimaLlegada = Number(buscarFilas().at(-1).querySelector("[name=llegada]").value) || 0;
  anadirFila([Math.min(ultimaLlegada + 1, LIMITES.llegada.maximo), 3, 1]);
  simularYGuardar();
});

document.getElementById("sim-copiar").addEventListener("click", (evento) => {
  copiarEnlace(evento.target);
});

tablaDeProcesos.addEventListener("click", (evento) => {
  const boton = evento.target.closest("button");

  if (boton !== null) {
    boton.closest("tr").remove();
    ponerNombres();
    simularYGuardar();
  }
});

window.addEventListener("hashchange", () => {
  leerDeLaDireccion();
  simular();
});

leerDeLaDireccion();
simular();
