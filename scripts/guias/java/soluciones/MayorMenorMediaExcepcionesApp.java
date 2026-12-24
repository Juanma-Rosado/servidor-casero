void main() {
  // Imprimimos la cabecera
  IO.println("MAYOR, MENOR Y MEDIA (A PRUEBA DE USUARIOS MALICIOSOS)");

  // Inicializamos las variables para pedir la cantidad de números
  boolean cantidadCorrecta = false;
  int cantidadNumeros = 0;

  // Pedimos la cantidad hasta que sea un entero mayor que cero
  while (!cantidadCorrecta) {
    try {
      cantidadNumeros = Integer.parseInt(IO.readln("¿Cuántos números deseas introducir?: "));
      if (cantidadNumeros <= 0) {
        IO.println("El valor introducido no es un número superior a cero. Inténtelo de nuevo");
      } else {
        cantidadCorrecta = true;
      }
    } catch (NumberFormatException e) {
      IO.println("El valor introducido no es un número entero correcto. Inténtelo de nuevo");
    }
  }

  // Inicializamos las variables para los cálculos
  double numero = 0;
  double suma = 0;
  double mayor = 0;
  double menor = 0;

  // Pedimos tantos números como se haya indicado
  for (int i = 1; i <= cantidadNumeros; i++) {
    // Reiniciamos el control de validación para cada número
    boolean numeroCorrecto = false;

    // Pedimos el número hasta que sea un real válido
    while (!numeroCorrecto) {
      try {
        numero = Double.parseDouble(IO.readln("Introduce el número " + i + ": "));
        numeroCorrecto = true;
      } catch (NumberFormatException e) {
        IO.println("El valor introducido no es un número real correcto. Inténtelo de nuevo");
      }
    }

    // Acumulamos el número para calcular la media
    suma += numero;

    // El primer número es, de momento, el mayor y el menor
    if (i == 1 || numero > mayor) {
      mayor = numero;
    }
    if (i == 1 || numero < menor) {
      menor = numero;
    }
  }

  // Mostramos los resultados
  IO.println("El mayor de los números introducidos ha sido: " + mayor);
  IO.println("El menor de los números introducidos ha sido: " + menor);
  IO.println("La media de todos los números vale: " + (suma / cantidadNumeros));
}