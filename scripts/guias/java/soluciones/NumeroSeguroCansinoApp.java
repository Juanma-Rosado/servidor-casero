void main() {
  // Imprimimos la cabecera
  IO.println("INTRODUCCIÓN DE NÚMERO SEGURA CANSINA");

  // Inicializamos la variable correcto
  boolean correcto = false;

  // Bucle while
  while (!correcto) {
    try {
      int num = Integer.parseInt(IO.readln("Introduce un número entero: "));
      IO.println("El número introducido es " + num);
      correcto = true;
    } catch (NumberFormatException e) {
      IO.println("El dato introducido no es un número válido");
    }
  }
}