// crontab.js: el probador de crontab de la guía de Ubuntu Server.
// Explica una línea campo por campo y dice las próximas veces que se ejecuta.
//
// Las reglas son las del cron de Ubuntu. Las he comparado con lo que hace el de verdad,
// cambiando el reloj de una máquina virtual.

// Milisegundos sin escribir antes de calcular: con la línea a medias saldría un error en cada tecla
const ESPERA_AL_ESCRIBIR = 300;

const CUANTAS_VECES = 5;

// Días que se miran hacia delante. En nueve años siempre hay un 29 de febrero
const DIAS_QUE_MIRAR = 366 * 9;

const DIAS = ["domingo", "lunes", "martes", "miércoles", "jueves", "viernes", "sábado"];

const MESES = [
  "enero", "febrero", "marzo", "abril", "mayo", "junio",
  "julio", "agosto", "septiembre", "octubre", "noviembre", "diciembre"
];

// Los cinco campos, en el orden de la línea. enIngles es como lo llama crontab en sus errores
const CAMPOS = [
  {
    nombre: "Minuto",
    enIngles: "minute",
    minimo: 0,
    maximo: 59,
    nombres: [],
    limites: "El minuto va de 0 a 59.",
    todos: "todos los minutos"
  },
  {
    nombre: "Hora",
    enIngles: "hour",
    minimo: 0,
    maximo: 23,
    nombres: [],
    limites: "La hora va de 0 a 23.",
    todos: "todas las horas"
  },
  {
    nombre: "Día del mes",
    enIngles: "day-of-month",
    minimo: 1,
    maximo: 31,
    nombres: [],
    limites: "El día del mes va de 1 a 31.",
    todos: "todos los días"
  },
  {
    nombre: "Mes",
    enIngles: "month",
    minimo: 1,
    maximo: 12,
    nombres: ["jan", "feb", "mar", "apr", "may", "jun", "jul", "aug", "sep", "oct", "nov", "dec"],
    limites: "El mes va de 1 a 12. También vale en inglés y con tres letras, como jan.",
    todos: "todos los meses"
  },
  {
    nombre: "Día de la semana",
    enIngles: "day-of-week",
    minimo: 0,
    maximo: 7,
    nombres: ["sun", "mon", "tue", "wed", "thu", "fri", "sat"],
    limites: "El día de la semana va de 0 a 7. También vale en inglés y con tres letras, como mon.",
    todos: "todos los días de la semana"
  }
];

const DIA_DEL_MES = 2;
const MES = 3;
const DIA_DE_LA_SEMANA = 4;

const ATAJOS = {
  "@yearly": "0 0 1 1 *",
  "@annually": "0 0 1 1 *",
  "@monthly": "0 0 1 * *",
  "@weekly": "0 0 * * 0",
  "@daily": "0 0 * * *",
  "@midnight": "0 0 * * *",
  "@hourly": "0 * * * *"
};

const casillaDeLaLinea = document.getElementById("cr-linea");
const mensajeDeError = document.querySelector("#crontab .calculadora__error");
const resultado = document.getElementById("crontab-resultado");

// 1. LEER LA LÍNEA

// "9" → 9 y "mon" → 1. Si no es ninguna de las dos cosas, o se sale, lanza el error
function leerValor(texto, campo) {
  const posicion = campo.nombres.indexOf(texto.toLowerCase());
  const valor = posicion === -1 ? Number(texto) : posicion + campo.minimo;

  if (!/^\d+$/.test(texto) && posicion === -1) {
    throw new Error("No se entiende «" + texto + "». " + campo.limites);
  }
  if (valor < campo.minimo || valor > campo.maximo) {
    throw new Error(campo.limites);
  }
  return valor;
}

// Un rango al revés, puesto como lo entiende cron: 22-6 → 22-23,0-6
function escribirAlDerecho(primero, ultimo, campo) {
  const esDeLaSemana = campo === CAMPOS[DIA_DE_LA_SEMANA];
  // La semana empieza en lunes, y el domingo ya va incluido como 7
  const principio = esDeLaSemana ? 1 : campo.minimo;
  const hastaElFinal = primero + "-" + campo.maximo;

  if (esDeLaSemana && ultimo === 0) {
    return hastaElFinal;
  }
  return hastaElFinal + "," + (ultimo === principio ? ultimo : principio + "-" + ultimo);
}

// Un trozo entre comas: *, 5, 1-5, */10 o 8-20/2. Devuelve todos sus valores
function leerTrozo(trozo, campo, avisos) {
  const partes = trozo.match(/^(\*|[a-z0-9]+)(?:-([a-z0-9]+))?(\/(\d+))?$/i);

  if (!partes || (partes[1] === "*" && partes[2])) {
    throw new Error("No se entiende «" + trozo + "». " + campo.limites);
  }
  if (partes[3] && partes[1] !== "*" && !partes[2]) {
    throw new Error("La barra solo va detrás de un asterisco o de un rango, como */10 o 8-20/2.");
  }

  const salto = partes[3] ? Number(partes[4]) : 1;
  const primero = partes[1] === "*" ? campo.minimo : leerValor(partes[1], campo);
  let ultimo = primero;

  if (partes[1] === "*") {
    ultimo = campo.maximo;
  } else if (partes[2]) {
    ultimo = leerValor(partes[2], campo);
  }
  if (salto === 0) {
    throw new Error("Después de la barra no puede ir un 0.");
  }
  if (primero > ultimo) {
    avisos.push("«" + trozo + "» está al revés. crontab lo acepta y no avisa, pero no se ejecuta nunca. Escríbelo como " +
      escribirAlDerecho(primero, ultimo, campo) + ".");
  }
  if (partes[1] === "*" && salto > campo.maximo) {
    avisos.push("«" + trozo + "» se pasa de " + campo.maximo + ": es como poner solo un " + campo.minimo + ".");
  } else if (partes[1] === "*" && (campo === CAMPOS[0] || campo === CAMPOS[1]) && (campo.maximo + 1) % salto !== 0) {
    // Cada 7 minutos no cabe justo en una hora: al empezar la siguiente, la cuenta vuelve a cero
    avisos.push("El último salto queda más corto: «" + trozo + "» vuelve a empezar en 0 cada " +
      (campo === CAMPOS[0] ? "hora." : "día."));
  }

  const valores = [];
  for (let valor = primero; valor <= ultimo; valor += salto) {
    valores.push(valor);
  }
  return valores;
}

// Un campo entero, sin repetidos y en orden. El domingo se guarda siempre como 7, para que vaya el último
function leerCampo(texto, campo, avisos) {
  const esDeLaSemana = campo === CAMPOS[DIA_DE_LA_SEMANA];
  const valores = texto.split(",").flatMap((trozo) => leerTrozo(trozo, campo, avisos));
  const arreglados = valores.map((valor) => esDeLaSemana && valor === 0 ? 7 : valor);

  return {
    texto: texto,
    valores: [...new Set(arreglados)].sort((uno, otro) => uno - otro),
    empiezaPorAsterisco: texto.startsWith("*")
  };
}

function leerLinea(linea) {
  const avisos = [];
  const palabras = linea.trim().split(/\s+/);
  const esAtajo = palabras[0].startsWith("@");

  if (palabras[0] === "") {
    throw new Error("Escribe una línea, como 0 9 * * 1-6.");
  }

  if (esAtajo && palabras[0] !== "@reboot" && !ATAJOS[palabras[0]]) {
    throw new Error("Ese atajo no existe. Van en minúsculas: @reboot, @hourly, @daily, @weekly, @monthly y @yearly.");
  }

  const textos = esAtajo ? (ATAJOS[palabras[0]] || "").split(" ") : palabras.slice(0, 5);
  const orden = palabras.slice(esAtajo ? 1 : 5).join(" ");

  if (/(^|[^\\])%/.test(orden)) {
    avisos.push("En la orden hay un % sin barra delante, y cron corta la línea ahí. Escríbelo como \\%.");
  }
  if (/^root\s/.test(orden)) {
    avisos.push("El usuario solo se pone en /etc/crontab y en /etc/cron.d. En crontab -e, cron buscaría un programa que se llame root.");
  }
  if (palabras[0] === "@reboot") {
    return { alArrancar: true, campos: [], avisos: avisos };
  }
  if (textos.length < 5) {
    throw new Error("Hacen falta cinco campos y hay " + textos.length + ".");
  }

  // cron lee 1-2-3 como si fuera 1-2 y no avisa. Aquí es un error, porque seguro que no era eso
  const conGuionDeMas = textos.find((texto) => /[^,]-[^,]+-/.test(texto));
  if (conGuionDeMas) {
    throw new Error("En «" + conGuionDeMas + "» sobra un guion.");
  }

  const campos = textos.map((texto, posicion) => {
    try {
      return leerCampo(texto, CAMPOS[posicion], avisos);
    } catch (error) {
      throw new Error(error.message + " crontab diría: bad " + CAMPOS[posicion].enIngles + ".");
    }
  });

  avisarDeLosDosDias(campos, avisos);
  return { alArrancar: false, campos: campos, avisos: avisos };
}

function avisarDeLosDosDias(campos, avisos) {
  const delMes = campos[DIA_DEL_MES];
  const deLaSemana = campos[DIA_DE_LA_SEMANA];

  if (delMes.texto === "*" || deLaSemana.texto === "*") {
    return;
  }
  if (delMes.empiezaPorAsterisco || deLaSemana.empiezaPorAsterisco) {
    avisos.push("Has puesto los dos días y uno empieza por asterisco: tienen que cumplirse los dos.");
  } else {
    avisos.push("Has puesto los dos días. Se ejecuta cuando se cumple uno cualquiera, no hace falta que coincidan.");
  }
}

// 2. CUÁNDO SE EJECUTA

function tocaEseDia(campos, dia) {
  const cumpleElDelMes = campos[DIA_DEL_MES].valores.includes(dia.getDate());
  // getDay da 0 en domingo, y aquí el domingo es el 7
  const cumpleElDeLaSemana = campos[DIA_DE_LA_SEMANA].valores.includes(dia.getDay() || 7);

  if (!campos[MES].valores.includes(dia.getMonth() + 1)) {
    return false;
  }
  if (campos[DIA_DEL_MES].empiezaPorAsterisco || campos[DIA_DE_LA_SEMANA].empiezaPorAsterisco) {
    return cumpleElDelMes && cumpleElDeLaSemana;
  }
  return cumpleElDelMes || cumpleElDeLaSemana;
}

function buscarVeces(campos, desde) {
  const [minutos, horas] = campos;
  const veces = [];
  const dia = new Date(desde.getFullYear(), desde.getMonth(), desde.getDate());

  for (let mirados = 0; mirados < DIAS_QUE_MIRAR && veces.length < CUANTAS_VECES; mirados++) {
    if (tocaEseDia(campos, dia)) {
      horas.valores.forEach((hora) => {
        minutos.valores.forEach((minuto) => {
          const momento = new Date(dia.getFullYear(), dia.getMonth(), dia.getDate(), hora, minuto);
          if (momento > desde) {
            veces.push(momento);
          }
        });
      });
    }
    dia.setDate(dia.getDate() + 1);
  }
  return veces.slice(0, CUANTAS_VECES);
}

// 3. ESCRIBIRLO CON PALABRAS

// ["lunes", "martes", "jueves"] → "lunes, martes y jueves"
function unir(palabras) {
  if (palabras.length < 2) {
    return palabras.join("");
  }
  return palabras.slice(0, -1).join(", ") + " y " + palabras[palabras.length - 1];
}

function escribirValores(valores, posicion) {
  const primero = valores[0];
  const ultimo = valores[valores.length - 1];
  const vanSeguidos = valores.length > 2 && ultimo - primero === valores.length - 1;
  let palabras = valores.map(String);

  if (posicion === MES) {
    palabras = valores.map((mes) => MESES[mes - 1]);
  }
  if (posicion === DIA_DE_LA_SEMANA) {
    palabras = valores.map((dia) => DIAS[dia % 7]);
  }
  if (valores.length === 0) {
    return "nunca";
  }
  if (vanSeguidos) {
    const conArticulo = posicion === MES || posicion === DIA_DE_LA_SEMANA ? ["de ", " a "] : ["del ", " al "];
    return conArticulo[0] + palabras[0] + conArticulo[1] + palabras[palabras.length - 1];
  }
  if (palabras.length > 12) {
    return palabras.slice(0, 5).join(", ") + "… hasta " + palabras[palabras.length - 1];
  }
  return unir(palabras);
}

function escribirFecha(fecha) {
  return DIAS[fecha.getDay()] + " " + fecha.getDate() + " de " + MESES[fecha.getMonth()] + " de " +
    fecha.getFullYear() + ", " + fecha.getHours() + ":" + String(fecha.getMinutes()).padStart(2, "0");
}

// 4. LA PÁGINA

function crearElemento(etiqueta, texto) {
  const elemento = document.createElement(etiqueta);
  elemento.textContent = texto;
  return elemento;
}

function pintarCampos(campos) {
  const filas = campos.map((campo, posicion) => {
    const fila = document.createElement("tr");
    const celdaDelTexto = document.createElement("td");
    const explicacion = campo.texto === "*" ? CAMPOS[posicion].todos : escribirValores(campo.valores, posicion);

    celdaDelTexto.append(crearElemento("code", campo.texto));
    fila.append(crearElemento("td", CAMPOS[posicion].nombre), celdaDelTexto, crearElemento("td", explicacion));
    return fila;
  });
  document.querySelector("#cr-campos tbody").replaceChildren(...filas);
}

function pintarVeces(linea) {
  const frase = document.getElementById("cr-frase");
  const veces = linea.alArrancar ? [] : buscarVeces(linea.campos, new Date());

  if (linea.alArrancar) {
    frase.textContent = "Se ejecuta una vez, cada vez que arranca el equipo.";
  } else if (veces.length === 0) {
    frase.textContent = "No hay ningún día que cumpla esto: no se ejecuta nunca.";
  } else {
    frase.textContent = "Las próximas veces:";
  }
  document.getElementById("cr-veces").replaceChildren(...veces.map((vez) => crearElemento("li", escribirFecha(vez))));
}

function probarLinea() {
  let linea;

  try {
    linea = leerLinea(casillaDeLaLinea.value);
  } catch (error) {
    mensajeDeError.textContent = error.message;
    mensajeDeError.hidden = false;
    resultado.hidden = true;
    return;
  }

  const cajaDeAvisos = document.getElementById("cr-avisos");
  mensajeDeError.hidden = true;
  resultado.hidden = false;
  document.getElementById("cr-campos").hidden = linea.alArrancar;
  cajaDeAvisos.hidden = linea.avisos.length === 0;
  cajaDeAvisos.replaceChildren(...linea.avisos.map((aviso) => crearElemento("p", aviso)));
  pintarCampos(linea.campos);
  pintarVeces(linea);
}

let espera;
casillaDeLaLinea.addEventListener("input", () => {
  clearTimeout(espera);
  espera = setTimeout(probarLinea, ESPERA_AL_ESCRIBIR);
});

// Con Intro no se envía nada: se calcula sin esperar
document.getElementById("crontab").addEventListener("submit", (evento) => {
  evento.preventDefault();
  probarLinea();
});

probarLinea();
