void main() {
  // Pedimos las dos cadenas
  String cadena1 = IO.readln("Introduce la primera cadena: ");
  String cadena2 = IO.readln("Introduce la segunda cadena: ");

  // Longitud, si están vacías y si solo tienen espacios
  int longitud1 = cadena1.length();
  int longitud2 = cadena2.length();
  boolean vacia1 = cadena1.isEmpty();
  boolean vacia2 = cadena2.isEmpty();
  boolean blanco1 = cadena1.isBlank();
  boolean blanco2 = cadena2.isBlank();

  IO.println();
  IO.println("Cadena1:");
  IO.println("Longitud: " + longitud1);
  IO.println("¿La cadena está vacía?: " + vacia1);
  IO.println("¿Sólo contiene caracteres en blanco?: " + blanco1);
  IO.println();

  IO.println("Cadena2:");
  IO.println("Longitud: " + longitud2);
  IO.println("¿La cadena está vacía?: " + vacia2);
  IO.println("¿Sólo contiene caracteres en blanco?: " + blanco2);
  IO.println();

  // Unimos las dos cadenas
  String concatenacion = cadena1 + cadena2;
  IO.println("Unión ambas cadenas: " + concatenacion);
  IO.println();

  // Comparamos si son iguales, con y sin distinguir mayúsculas
  boolean sonIgualesExactas = cadena1.equals(cadena2);
  boolean sonIgualesIgnorandoMayusculas = cadena1.equalsIgnoreCase(cadena2);

  IO.println("¿Ambas cadenas son iguales?: " + sonIgualesExactas);
  IO.println("¿Ambas cadenas son iguales (ignorando mayúsculas)?: " + sonIgualesIgnorandoMayusculas);
  IO.println();

  // Comparamos el orden alfabético: negativo, cero o positivo
  int valorCompararAlfabeticamenteSensibleMayusculas = cadena1.compareTo(cadena2);
  int valorCompararAlfabeticamenteNoSensibleMayusculas = cadena1.compareToIgnoreCase(cadena2);

  IO.println("Comparación alfabética (Sensible a mayúsculas): " + valorCompararAlfabeticamenteSensibleMayusculas);
  IO.println("Comparación alfabética (No sensible a mayúsculas): " + valorCompararAlfabeticamenteNoSensibleMayusculas);
  IO.println();

  // ¿La primera contiene a la segunda?
  boolean laPrimeraContieneALaSegunda = cadena1.contains(cadena2);
  IO.println("¿La primera cadena contiene a la segunda?: " + laPrimeraContieneALaSegunda);
  IO.println();

  // ¿La primera empieza por la segunda?
  boolean laPrimeraComienzaPorLaSegunda = cadena1.startsWith(cadena2);
  IO.println("¿La primera cadena comienza por la segunda?: " + laPrimeraComienzaPorLaSegunda);
  IO.println();

  // ¿La primera termina por la segunda?
  boolean laPrimeraTerminaPorLaSegunda = cadena1.endsWith(cadena2);
  IO.println("¿La primera cadena termina por la segunda?: " + laPrimeraTerminaPorLaSegunda);
  IO.println();

  // Primer y último carácter de la primera cadena
  char primerCaracter = cadena1.charAt(0);
  char ultimoCaracter = cadena1.charAt(cadena1.length() - 1);

  IO.println("Primer carácter de la primera cadena: " + primerCaracter);
  IO.println("Último carácter de la primera cadena: " + ultimoCaracter);
  IO.println();

  // La primera cadena sin su primer carácter
  String primeraCadenaSinPrimerCaracter = cadena1.substring(1);
  IO.println("Primera cadena sin el primer carácter: "+ primeraCadenaSinPrimerCaracter);
  IO.println();

  // La primera cadena en minúsculas y en mayúsculas
  String primeraCadenaMinusculas = cadena1.toLowerCase();
  String primeraCadenaMayusculas = cadena1.toUpperCase();

  IO.println("Primera cadena con todas las letras en minúscula: " + primeraCadenaMinusculas);
  IO.println("Primera cadena con todas las letras en mayúscula: " + primeraCadenaMayusculas);
}