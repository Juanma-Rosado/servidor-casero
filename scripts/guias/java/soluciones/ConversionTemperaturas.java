void main() {
  // Creamos la constante de la equivalencia entre celcius y kelvin
  final double KELVIN_BASE = 273.15;

  // Imprimimos el enunciado
  IO.println("CONVERSIÓN DE TEMPERATURAS");

  // Pedimos la temperatura en grados Celsius
  double celsius = Double.parseDouble(IO.readln("Introduzca una temperatura en grados Celsius: "));

  // Calculamos la temperatura en grados Fahrenheit
  int fahrenheit = (int) ((celsius * (9 / 5.0)) + 32);

  // Calculamos la temperatura en grados Kelvin
  int kelvin = (int) (celsius + KELVIN_BASE);

  // Imprimimos los resultados
  IO.println("La temperatura " + celsius + " en grados Celsius equivale a " + fahrenheit + " grados Fahrenheit y " + kelvin + " grados Kelvin");
}
