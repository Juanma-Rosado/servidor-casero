void main() {
  // Imprimimos la cabecera
  IO.println("CALCULO DE FACTORES PRIMOS");

  // Solicitamos un número entero mayor que 1
  int num = Integer.parseInt(IO.readln("Introduce un número entero mayor que 1 para descomponerlo en factores primos: "));

  // Bucle for
  for (int i = 2; i <= num; i++) {
    while (num % i == 0) {
      IO.println(i + " es un factor primo");
      num /= i;
    }
  }
}