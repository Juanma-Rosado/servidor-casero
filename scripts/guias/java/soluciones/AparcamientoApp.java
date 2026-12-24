void main() {
  // Imprimimos la cabecera
  IO.println("TARIFA DEL APARCAMIENTO");

  try {
    int minutos = Integer.parseInt(IO.readln("Introduce los minutos: "));

    // Comprobamos los minutos y elegimos la tarifa
    if (minutos <= 0 || minutos > 1440) {
      IO.println("Los minutos tienen que estar entre 1 y 1440");
    } else if (minutos <= 30) {
      IO.println("Gratis");
    } else if (minutos <= 120) {
      IO.println("Son 2 €");
    } else {
      IO.println("Son 6 €");
    }
  } catch (NumberFormatException error) {
    IO.println("Los minutos tienen que ser un número entero");
  }
}
