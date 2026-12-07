void main() {
  // Imprimimos la cabecera
  IO.println("AÑOS BISIESTOS");

  // Solicitamos el año
  int ano = Integer.parseInt(IO.readln("Introduce un año: "));

  // Calculamos si es bisiesto o no
  if ((ano % 4 == 0) && ((ano % 100 != 0) || (ano % 400 == 0))) {
    IO.println("El año " + ano + " es bisiesto");
  } else {
    IO.println("El año " + ano + " NO es bisiesto");
  }

}