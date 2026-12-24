void main() {
  // Pido la cantidad invertida de la persona1
  double inversionPersona1 = Double.parseDouble(IO.readln("¿Cuanto ha invertido la persona1?: "));

  // Pido la cantidad invertida de la persona2
  double inversionPersona2 = Double.parseDouble(IO.readln("¿Cuanto ha invertido la persona2?: "));

  // Pido la cantidad invertida de la persona3
  double inversionPersona3 = Double.parseDouble(IO.readln("¿Cuanto ha invertido la persona3?: "));

  // Calculo la inversión total
  double inversionTotal = inversionPersona1 + inversionPersona2 + inversionPersona3;

  // Calculo el porcentaje de cada persona
  double porcentajePersona1 = inversionPersona1 / inversionTotal * 100;
  double porcentajePersona2 = inversionPersona2 / inversionTotal * 100;
  double porcentajePersona3 = inversionPersona3 / inversionTotal * 100;

  // Imprimo el resultado
  IO.println("El porcentaje de inversión de cada persona es: ");
  IO.println("Persona 1: " + porcentajePersona1 + "%");
  IO.println("Persona 2: " + porcentajePersona2 + "%");
  IO.println("Persona 3: " + porcentajePersona3 + "%");

}