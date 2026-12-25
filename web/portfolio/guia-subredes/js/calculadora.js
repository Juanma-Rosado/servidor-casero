// calculadora.js: las tres calculadoras de la guía de subredes.
//  - Datos de una red: con una IP y su máscara saca la red, el rango y el broadcast.
//  - Subredes iguales: divide una red en trozos del mismo tamaño.
//  - VLSM: reparte una red según los hosts que pide cada subred.
//
// Una dirección IP son 32 bits. Para hacer cuentas la paso a un número entero
// y solo la escribo con puntos al enseñarla.

const BITS_DE_UNA_IP = 32;

// Con menos de 2 bits de host no queda sitio para ningún host
const MASCARA_MENOR = 8;
const MASCARA_MAYOR = 30;

// Las subredes que se enseñan como mucho: con miles, el navegador se atasca
const FILAS_COMO_MAXIMO = 256;

// Milisegundos sin escribir antes de calcular: con la IP a medias saldría un error en cada tecla
const ESPERA_AL_ESCRIBIR = 300;

const ORDINALES = ["primer", "segundo", "tercer", "cuarto"];

// Las direcciones que no son públicas
const RANGOS_ESPECIALES = [
  { red: "0.0.0.0", bitsDeRed: 8, nombre: "Reservada" },
  { red: "10.0.0.0", bitsDeRed: 8, nombre: "Privada" },
  { red: "100.64.0.0", bitsDeRed: 10, nombre: "Reservada para los operadores (CGNAT)" },
  { red: "127.0.0.0", bitsDeRed: 8, nombre: "Loopback, el propio equipo" },
  { red: "169.254.0.0", bitsDeRed: 16, nombre: "Automática, cuando no hay DHCP" },
  { red: "172.16.0.0", bitsDeRed: 12, nombre: "Privada" },
  { red: "192.168.0.0", bitsDeRed: 16, nombre: "Privada" },
  { red: "224.0.0.0", bitsDeRed: 4, nombre: "Multicast" },
  { red: "240.0.0.0", bitsDeRed: 4, nombre: "Reservada para pruebas" }
];

// 1. CUENTAS

// "192.168.10.77" → 3232238157. Si no es una IP, devuelve null
function leerIp(texto) {
  // En algunos móviles el teclado de números tiene coma en vez de punto
  const partes = texto.trim().replaceAll(",", ".").split(".");
  const sonOctetos = partes.every((parte) => /^\d{1,3}$/.test(parte) && Number(parte) <= 255);

  if (partes.length !== 4 || !sonOctetos) {
    return null;
  }
  return partes.reduce((total, parte) => total * 256 + Number(parte), 0);
}

// 3232238157 → "192.168.10.77"
function escribirIp(numero) {
  const octetos = [];
  let resto = numero;

  for (let posicion = 0; posicion < 4; posicion++) {
    octetos.unshift(resto % 256);
    resto = Math.floor(resto / 256);
  }
  return octetos.join(".");
}

// 3232238157 → "11000000.10101000.00001010.01001101"
function escribirEnBinario(numero) {
  const bits = numero.toString(2).padStart(BITS_DE_UNA_IP, "0");
  return bits.match(/\d{8}/g).join(".");
}

// Con /26 quedan 6 bits de host, y 2 elevado a 6 son 64 direcciones
function contarDirecciones(bitsDeRed) {
  return 2 ** (BITS_DE_UNA_IP - bitsDeRed);
}

// 26 → 255.255.255.192, como número
function calcularMascara(bitsDeRed) {
  return 2 ** BITS_DE_UNA_IP - contarDirecciones(bitsDeRed);
}

// Los bits que hacen falta para llegar a una cantidad: para 5 son 3, porque 2 elevado a 3 es 8
function contarBits(cantidad) {
  let bits = 0;
  while (2 ** bits < cantidad) {
    bits++;
  }
  return bits;
}

function calcularRed(ip, bitsDeRed) {
  const direcciones = contarDirecciones(bitsDeRed);
  // Quitarle a la IP lo que sobra al dividir es lo mismo que poner a 0 los bits de host
  const red = ip - ip % direcciones;
  const broadcast = red + direcciones - 1;

  return {
    bitsDeRed: bitsDeRed,
    red: red,
    primera: red + 1,
    ultima: broadcast - 1,
    broadcast: broadcast,
    hosts: direcciones - 2
  };
}

function buscarClase(ip) {
  const primerOcteto = Math.floor(ip / 2 ** 24);

  if (primerOcteto < 128) {
    return "A";
  }
  if (primerOcteto < 192) {
    return "B";
  }
  if (primerOcteto < 224) {
    return "C";
  }
  return primerOcteto < 240 ? "D" : "E";
}

function buscarTipo(ip) {
  const rango = RANGOS_ESPECIALES.find((especial) => {
    return calcularRed(ip, especial.bitsDeRed).red === leerIp(especial.red);
  });
  return rango ? rango.nombre : "Pública";
}

function dividirEnIguales(redGrande, cantidad) {
  const bitsNuevos = redGrande.bitsDeRed + contarBits(cantidad);
  const subredes = [];

  if (bitsNuevos > MASCARA_MAYOR) {
    return null;
  }
  for (let numero = 0; numero < Math.min(2 ** contarBits(cantidad), FILAS_COMO_MAXIMO); numero++) {
    subredes.push(calcularRed(redGrande.red + numero * contarDirecciones(bitsNuevos), bitsNuevos));
  }
  return subredes;
}

function repartirConVlsm(redGrande, pedidos) {
  // De más hosts a menos: así cada subred empieza justo donde acaba la anterior
  const ordenados = [...pedidos].sort((uno, otro) => otro - uno);
  let libre = redGrande.red;

  return ordenados.map((hosts) => {
    // Los 2 de más son la dirección de red y la de broadcast
    const bitsDeHost = contarBits(hosts + 2);
    const subred = calcularRed(libre, BITS_DE_UNA_IP - bitsDeHost);
    subred.pedidos = hosts;
    libre = subred.broadcast + 1;
    return subred;
  });
}

// 2. PINTAR LOS RESULTADOS

// 16777214 → "16.777.214"
function escribirCantidad(numero) {
  return numero.toLocaleString("es-ES");
}

function crearFila(etiqueta, valores) {
  const fila = document.createElement("tr");

  for (const valor of valores) {
    const celda = document.createElement(etiqueta);
    celda.textContent = valor;
    fila.append(celda);
  }
  return fila;
}

function rellenarTabla(tabla, cabeceras, filas) {
  tabla.replaceChildren(
    crearFila("th", cabeceras),
    ...filas.map((valores) => crearFila("td", valores))
  );
}

function escribirRed(red) {
  return escribirIp(red.red) + "/" + red.bitsDeRed;
}

// Una línea de las cuentas en binario, con los bits de red en negrita
function crearLineaDeBits(nombre, numero, bitsDeRed) {
  const bits = escribirEnBinario(numero);
  // Los puntos también ocupan sitio: hay uno cada 8 bits
  const corte = bitsDeRed + Math.floor((bitsDeRed - 1) / 8);
  const bitsDeLaRed = document.createElement("b");

  bitsDeLaRed.textContent = bits.slice(0, corte);
  return [nombre.padEnd(11), bitsDeLaRed, bits.slice(corte) + "   " + escribirIp(numero) + "\n"];
}

// "Las redes /26 van de 64 en 64 en el cuarto número."
function explicarSalto(bitsDeRed) {
  const octeto = Math.ceil(bitsDeRed / 8);
  const salto = 2 ** (octeto * 8 - bitsDeRed);
  const bitsDeHost = BITS_DE_UNA_IP - bitsDeRed;

  return "Quedan " + bitsDeHost + " bits de host. Las redes /" + bitsDeRed + " van de " + salto + " en " + salto
    + " en el " + ORDINALES[octeto - 1] + " número.";
}

// Con un error se esconden los resultados, porque serían los de antes
function mostrarError(formulario, mensaje) {
  const aviso = formulario.querySelector(".calculadora__error");

  aviso.textContent = mensaje;
  aviso.hidden = mensaje === "";
  document.getElementById(formulario.id + "-resultado").hidden = mensaje !== "";
}

// 3. LAS TRES CALCULADORAS

// Si se pega la IP con su máscara, "10.0.0.0/22", la máscara pasa al desplegable
function separarMascara(formulario) {
  const [ip, mascara] = formulario.elements.ip.value.split("/");
  const bitsDeRed = Number(mascara);

  if (Number.isInteger(bitsDeRed) && bitsDeRed >= MASCARA_MENOR && bitsDeRed <= MASCARA_MAYOR) {
    formulario.elements.ip.value = ip.trim();
    formulario.elements.mascara.value = bitsDeRed;
  }
}

// Lee la IP y la máscara de un formulario. Si la IP está mal, avisa y devuelve null
function leerRedDelFormulario(formulario) {
  separarMascara(formulario);
  const ip = leerIp(formulario.elements.ip.value);

  if (ip === null) {
    mostrarError(formulario, "Esa IP no es correcta. Son cuatro números del 0 al 255 separados por puntos."
      + " Si la escribes con su máscara, tiene que ser de /" + MASCARA_MENOR + " a /" + MASCARA_MAYOR + ".");
    return null;
  }
  mostrarError(formulario, "");
  return calcularRed(ip, Number(formulario.elements.mascara.value));
}

function calcularDatos(formulario) {
  const red = leerRedDelFormulario(formulario);

  if (red === null) {
    return;
  }
  const ip = leerIp(formulario.elements.ip.value);

  rellenarTabla(document.getElementById("datos-tabla"), ["Dato", "Resultado"], [
    ["Dirección de red", escribirRed(red)],
    ["Primera IP", escribirIp(red.primera)],
    ["Última IP", escribirIp(red.ultima)],
    ["Broadcast", escribirIp(red.broadcast)],
    ["Hosts", escribirCantidad(red.hosts)],
    ["Máscara", escribirIp(calcularMascara(red.bitsDeRed))],
    ["Clase", buscarClase(ip)],
    ["Tipo", buscarTipo(ip)]
  ]);
  document.getElementById("datos-bits").replaceChildren(
    ...crearLineaDeBits("IP", ip, red.bitsDeRed),
    ...crearLineaDeBits("Máscara", calcularMascara(red.bitsDeRed), red.bitsDeRed),
    ...crearLineaDeBits("Red", red.red, red.bitsDeRed),
    ...crearLineaDeBits("Broadcast", red.broadcast, red.bitsDeRed)
  );
  document.getElementById("datos-salto").textContent = explicarSalto(red.bitsDeRed);
}

function calcularIguales(formulario) {
  const redGrande = leerRedDelFormulario(formulario);
  const cantidad = Number(formulario.elements.cantidad.value);

  if (redGrande === null) {
    return;
  }
  if (!Number.isInteger(cantidad) || cantidad < 2) {
    mostrarError(formulario, "Escribe cuántas subredes quieres. Tienen que ser 2 o más.");
    return;
  }
  const subredes = dividirEnIguales(redGrande, cantidad);

  if (subredes === null) {
    mostrarError(formulario, "No se puede: harían falta " + contarBits(cantidad) + " bits y en " + escribirRed(redGrande)
      + " solo se pueden coger " + (MASCARA_MAYOR - redGrande.bitsDeRed) + ".");
    return;
  }
  const bits = contarBits(cantidad);
  const total = 2 ** bits;
  const cortadas = total > subredes.length ? " La tabla enseña las " + FILAS_COMO_MAXIMO + " primeras." : "";

  document.getElementById("iguales-cuentas").textContent = "Bits que se cogen: " + bits + ". Salen " + escribirCantidad(total)
    + " subredes /" + subredes[0].bitsDeRed + " (" + escribirIp(calcularMascara(subredes[0].bitsDeRed)) + ") de "
    + escribirCantidad(subredes[0].hosts) + " hosts." + cortadas;
  rellenarTabla(
    document.getElementById("iguales-tabla"),
    ["Subred", "Red", "Primera IP", "Última IP", "Broadcast"],
    subredes.map((subred, posicion) => [
      posicion + 1,
      escribirRed(subred),
      escribirIp(subred.primera),
      escribirIp(subred.ultima),
      escribirIp(subred.broadcast)
    ])
  );
}

function calcularVlsm(formulario) {
  const redGrande = leerRedDelFormulario(formulario);
  const pedidos = formulario.elements.hosts.value.split(/\D+/).map(Number).filter((hosts) => hosts > 0);

  if (redGrande === null) {
    return;
  }
  if (pedidos.length === 0) {
    mostrarError(formulario, "Escribe los hosts de cada subred separados por comas.");
    return;
  }
  const subredes = repartirConVlsm(redGrande, pedidos);
  const ocupadas = subredes.reduce((total, subred) => total + contarDirecciones(subred.bitsDeRed), 0);
  const direcciones = contarDirecciones(redGrande.bitsDeRed);

  if (ocupadas > direcciones) {
    mostrarError(formulario, "No caben: hacen falta " + escribirCantidad(ocupadas) + " direcciones y "
      + escribirRed(redGrande) + " tiene " + escribirCantidad(direcciones) + ".");
    return;
  }
  document.getElementById("vlsm-cuentas").textContent = "Se ocupan " + escribirCantidad(ocupadas) + " direcciones de "
    + escribirCantidad(direcciones) + ". Quedan " + escribirCantidad(direcciones - ocupadas) + " libres.";
  rellenarTabla(
    document.getElementById("vlsm-tabla"),
    ["Piden", "Caben", "Red", "Primera IP", "Última IP", "Broadcast"],
    subredes.map((subred) => [
      escribirCantidad(subred.pedidos),
      escribirCantidad(subred.hosts),
      escribirRed(subred),
      escribirIp(subred.primera),
      escribirIp(subred.ultima),
      escribirIp(subred.broadcast)
    ])
  );
}

// Llena el desplegable con todas las máscaras: "/26 · 255.255.255.192"
function rellenarMascaras(desplegable) {
  const elegida = Number(desplegable.dataset.elegida);

  for (let bitsDeRed = MASCARA_MENOR; bitsDeRed <= MASCARA_MAYOR; bitsDeRed++) {
    const texto = "/" + bitsDeRed + " · " + escribirIp(calcularMascara(bitsDeRed));
    desplegable.append(new Option(texto, bitsDeRed, bitsDeRed === elegida, bitsDeRed === elegida));
  }
}

function prepararCalculadora(identificador, calcular) {
  const formulario = document.getElementById(identificador);
  let espera;

  rellenarMascaras(formulario.elements.mascara);
  formulario.addEventListener("input", () => {
    clearTimeout(espera);
    espera = setTimeout(() => {
      calcular(formulario);
    }, ESPERA_AL_ESCRIBIR);
  });
  // Al pulsar Intro no hay que mandar nada: el resultado ya está puesto
  formulario.addEventListener("submit", (evento) => {
    evento.preventDefault();
  });
  calcular(formulario);
}

prepararCalculadora("datos", calcularDatos);
prepararCalculadora("iguales", calcularIguales);
prepararCalculadora("vlsm", calcularVlsm);
