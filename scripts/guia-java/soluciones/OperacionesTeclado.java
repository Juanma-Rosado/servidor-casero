void main() {
  // Pedimos los 2 números enteros
  int num1 = Integer.parseInt(IO.readln("Introduce un número entero: "));
  int num2 = Integer.parseInt(IO.readln("Introduce otro número entero: "));

  // Hago e imprimo las operaciones

  // Suma
  IO.println("La suma de " + num1 + " y " + num2 + " es " + (num1 + num2));

  // Diferencia
  IO.println("La diferencia de " + num1 + " y " + num2 + " es " + (num1 - num2));

  // Producto
  IO.println("El producto de " + num1 + " y " + num2 + " es " + (num1 * num2));

  // División
  IO.println("La división de " + num1 + " y " + num2 + " es " + (num1 / num2));

  // Módulo
  IO.println("El módulo de " + num1 + " y " + num2 + " es " + (num1 % num2));
}