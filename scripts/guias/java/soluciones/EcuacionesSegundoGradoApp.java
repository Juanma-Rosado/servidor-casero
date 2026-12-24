void main() {
  // Imprimimos la cabecera
  IO.println("PROGRAMA DE CÁLCULO DE ECUACIONES DE SEGUNDO GRADO");

  // Solicitamos los valores del coeficiente
  double a = Double.parseDouble(IO.readln("Introduce el valor del coeficiente a: "));
  double b = Double.parseDouble(IO.readln("Introduce el valor del coeficiente b: "));
  double c = Double.parseDouble(IO.readln("Introduce el valor del coeficiente c: "));

  // Calculamos el discriminante
  double discriminante = b * b - 4 * a * c;

  // Programa principal
  if (discriminante > 0) {
    double x1 = (-b + Math.sqrt(discriminante)) / (2 * a);
    double x2 = (-b - Math.sqrt(discriminante)) / (2 * a);
    IO.println("La ecuación tiene 2 soluciones: " + x1 + " y " + x2);
  } else if (discriminante == 0) {
    double x = -b / (2 * a);
    IO.println("La ecuación tiene 1 solución: " + x);
  } else {
    IO.println("La ecuación no tiene soluciones reales");
  }

}