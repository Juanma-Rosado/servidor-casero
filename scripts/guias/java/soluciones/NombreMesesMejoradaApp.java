void main() {
  // Imprimimos la cabecera
  IO.println("NOMBRES DE MES");

  // Solicitamos la posición del mes
  int mes = Integer
      .parseInt(IO.readln("Introduce un número entero del 1 al 12 y te diré que mes ocupa esa posición: "));

  // Programa principal con switch
  String nombre;
  switch (mes) {
    case 1:
      nombre = "Enero";
      break;
    case 2:
      nombre = "Febrero";
      break;
    case 3:
      nombre = "Marzo";
      break;
    case 4:
      nombre = "Abril";
      break;
    case 5:
      nombre = "Mayo";
      break;
    case 6:
      nombre = "Junio";
      break;
    case 7:
      nombre = "Julio";
      break;
    case 8:
      nombre = "Agosto";
      break;
    case 9:
      nombre = "Septiembre";
      break;
    case 10:
      nombre = "Octubre";
      break;
    case 11:
      nombre = "Noviembre";
      break;
    case 12:
      nombre = "Diciembre";
      break;
    default:
      nombre = null;
  }

  if (nombre == null) {
    IO.println("Introdujiste una posición no válida. Debe ser un número entre 1 y 12, ambos inclusive");
  } else {
    IO.println("El mes con posición " + mes + " tiene el nombre \"" + nombre + "\"");
  }
}