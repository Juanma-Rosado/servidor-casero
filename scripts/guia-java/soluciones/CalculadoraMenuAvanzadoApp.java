void main() {
  // Imprimimos la cabecera
  IO.println("CALCULADORA POR MENU AVANZADA");

  // Inicializamos las variables
  int num1;
  int num2;
  String letra;
  String confirmacion;

  // Bucle do while
  do {
    num1 = Integer.parseInt(IO.readln("Introduzca un número entero: "));
    num2 = Integer.parseInt(IO.readln("Introduzca otro número entero: "));
    letra = IO
        .readln(
            "Introduzca la operación a realizar (s=suma, r=resta, p=producto, d=division, m=resto de la división): ")
        .toLowerCase();
    switch (letra) {
      case "s":
        IO.println("La suma de " + num1 + " más " + num2 + " vale " + (num1 + num2));
        break;
      case "r":
        IO.println("La resta de " + num1 + " menos " + num2 + " vale " + (num1 - num2));
        break;
      case "p":
        IO.println("El producto de " + num1 + " por " + num2 + " vale " + (num1 * num2));
        break;
      case "d":
        IO.println("El cociente de la división de " + num1 + " entre " + num2 + " vale " + (num1 / num2));
        break;
      case "m":
        IO.println("El resto de la división de " + num1 + " entre " + num2 + " vale " + (num1 % num2));
        break;
      default:
        IO.println("La operación seleccionada no es correcta ('" + letra + "')");
    }
    confirmacion = IO.readln("¿Quiere continuar realizando operaciones (c) o terminar (t): ").toLowerCase();
  } while (confirmacion.equals("c"));
  IO.println("Terminando programa");
}