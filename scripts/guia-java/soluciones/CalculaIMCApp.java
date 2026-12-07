void main() {
  // Imprimimos la cabecera
  IO.println("PROGRAMA DE CÁLCULO DE ÍNDICE DE MASA CORPORAL");

  // Solicitamos el peso en kg
  double peso = Double.parseDouble(IO.readln("Introduce tu peso (en kg): "));

  // Solicitamos la altura en metros
  double altura = Double.parseDouble(IO.readln("Introduce tu altura (en metros): "));

  // Calculamos el IMC
  double imc = peso / (altura * altura);

  // Como cada else if solo se mira si fallan los anteriores, basta con el límite de arriba
  if (imc < 16) {
    IO.println("Su IMC es de " + imc + ", con un diagnóstico de ingreso en hospital por infrapeso");
  } else if (imc < 17) {
    IO.println("Su IMC es de " + imc + ", con un diagnóstico de infrapeso");
  } else if (imc <= 18) {
    IO.println("Su IMC es de " + imc + ", con un diagnóstico de bajo peso");
  } else if (imc <= 25) {
    IO.println("Su IMC es de " + imc + ", con un diagnóstico de peso normal (saludable)");
  } else if (imc <= 30) {
    IO.println("Su IMC es de " + imc + ", con un diagnóstico de sobrepeso (obesidad de grado I)");
  } else if (imc <= 35) {
    IO.println("Su IMC es de " + imc + ", con un diagnóstico de sobrepeso crónico (obesidad de grado II)");
  } else if (imc <= 40) {
    IO.println("Su IMC es de " + imc + ", con un diagnóstico de obesidad premórbida (obesidad de grado III)");
  } else {
    IO.println("Su IMC es de " + imc + ", con un diagnóstico de obesidad mórbida (obesidad de grado IV)");
  }
}