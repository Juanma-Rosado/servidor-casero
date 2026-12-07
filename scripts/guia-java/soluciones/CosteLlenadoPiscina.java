void main() {
  /*
   * Formulas: Volumen = largo * ancho * altura Litros = volumen * 1000
   */

  // Pedimos el largo de la piscina
  double largo = Double.parseDouble(IO.readln("Introduce el largo de tu piscina: "));

  // Pedimos el ancho de la piscina
  double ancho = Double.parseDouble(IO.readln("Introduce el ancho de tu piscina: "));

  // Pedimos la altura de la piscina
  double altura = Double.parseDouble(IO.readln("Introduce la altura de tu piscina: "));

  // Pedimos el precio por litro de agua
  double precioLitroAgua = Double.parseDouble(IO.readln("Introduce el precio por litro de agua: "));

  // Calculamos el volumen de la piscina (l3)
  double volumen = largo * ancho * altura;

  // Calculamos los litros de la piscina
  double litros = volumen * 1000;

  // Calculamos el precio del llenado de la piscina
  double precioLlenado = litros * precioLitroAgua;

  // Imprimimos el resultado
  IO.println("Tu piscina tiene un total de " + litros + "L, y llenarla costará " + precioLlenado + "€");

}
