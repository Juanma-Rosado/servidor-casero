void main() {
  // Imprimimos la cabecera
  IO.println("TRIÁNGULO DE NÚMEROS");

  // Inicializo la variable altura
  int altura;

  do {
    // Solicitamos la altura
    altura = Integer.parseInt(IO.readln("Introduce la altura del triángulo (entero mayor que cero): "));
    if (altura <= 0) {
      IO.println("Error. La altura tiene que ser mayor que cero.");
    }
  } while (altura <= 0);
  // Bucle for
  for (int i = 1; i <= altura; i++) {
    for (int j = 1; j <= i; j++) {
      IO.print(j);
    }
    for (int j = i - 1; j >= 1; j--) {
      IO.print(j);
    }
    IO.println();
  }
}