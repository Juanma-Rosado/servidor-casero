void main() {
  // Imprimimos la cabecera
  IO.println("DIVISORES DE UN NÚMERO");

  // Solicitamos un número entero mayor de 0
  int num = Integer.parseInt(IO.readln("Introduce un número entero para que calcule sus divisores: "));

  if (num > 0) {
    for (int i = 1; i <= num; i++) {
      if (num % i == 0) {
        IO.println("Es divisible por " + i);
      }
    }
  } else {
    IO.println("Error. Introduce un número mayor que 0.");
  }

}