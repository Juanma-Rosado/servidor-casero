void main() {
  // Pedimos un numero entero
  int numero = Integer.parseInt(IO.readln("Introduce un número entero: "));

  // Creamos una variable booleana para ver si no tiene 2 digitos
  boolean noTiene2Digitos = !(numero >= 10 && numero < 100);

  // Imprimimos el resultado
  IO.println("¿No tiene 2 dígitos?: " + noTiene2Digitos);

}