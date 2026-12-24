void main() {
  // Imprimimos la cabecera
  IO.println("MAYOR, MENOR Y MEDIA");

  // Solicitamos la cantidad de valores a introducir
  int numIntroducir = Integer.parseInt(IO.readln("¿Cuántos números deseas introducir?: "));

  // Programa principal
  if (numIntroducir > 0) {
    int contador = 1;
    double primero = Double.parseDouble(IO.readln("Introduce el número " + contador + ": "));
    double max = primero;
    double min = primero;
    double suma = primero;

    for (contador = 2; contador <= numIntroducir; contador++) {
      double num = Double.parseDouble(IO.readln("Introduce el número " + contador + ": "));
      if (num > max) {
        max = num;
      }
      if (num < min) {
        min = num;
      }
      suma += num;
    }

    // Calculamos la media
    double media = suma / numIntroducir;

    // Imprimimos los resultados
    IO.println("El mayor de los números introducidos ha sido: " + max);
    IO.println("El menor de los números introducidos ha sido: " + min);
    IO.println("La media de todos los números vale: " + media);

  } else {
    IO.println("Error. Debes introducir al menos un número");
  }
}