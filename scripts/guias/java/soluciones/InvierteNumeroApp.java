void main() {
  // Imprimimos la cabecera
  IO.println("INVERSIÓN DE NÚMEROS");

  // Solicitamos un número entero positivo
  int num = Integer.parseInt(IO.readln("Introduce un número entero positivo: "));
  int original = num;
  int invertido = 0;
  int cifra;

  // Bucle para invertir
  while (original != 0) {
    cifra = original % 10;
    invertido = invertido * 10 + cifra;
    original = original / 10;
  }
  // Imprimimos el resultado
  IO.println("El resultado de invertir el número " + num + " es " + invertido);
}