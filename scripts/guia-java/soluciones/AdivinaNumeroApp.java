
// Importamos solo la clase Random, que genera los números aleatorios
import java.util.Random;

void main() {
  // Constantes del juego: rango del número secreto y máximo de intentos
  final int MIN_NUMERO = 1;
  final int MAX_NUMERO = 100;
  final int MAX_INTENTOS = 10;

  // Mostramos el título del programa
  IO.println("ADIVINA EL NÚMERO");

  // Declaramos las variables que se usan durante todo el programa
  Random random = new Random();
  int numIntroducido;
  int intento;
  boolean fueraDeRango;
  String jugar;

  // Bucle de partidas: se repite mientras el usuario quiera jugar otra
  do {
    // Avisamos del inicio de una nueva partida
    IO.println("NUEVO JUEGO");

    // Reiniciamos el contador de intentos para la nueva partida
    intento = 0;

    // Generamos el número secreto entre MIN_NUMERO y MAX_NUMERO, ambos incluidos
    int numeroSecreto = random.nextInt(MAX_NUMERO - MIN_NUMERO + 1) + MIN_NUMERO;

    // Explicamos al usuario en qué rango está el número secreto
    IO.println("He pensado un número entre " + MIN_NUMERO + " y " + MAX_NUMERO + ". Intenta adivinarlo");

    // Bucle de intentos: termina al acertar o al agotar los intentos
    do {
      // Contamos el intento actual
      intento++;

      // Pedimos el número hasta que esté dentro del rango permitido
      do {
        numIntroducido = Integer.parseInt(
            IO.readln("Intento " + intento + ". Introduce un número entre " + MIN_NUMERO + " y " + MAX_NUMERO + ": "));
        fueraDeRango = numIntroducido < MIN_NUMERO || numIntroducido > MAX_NUMERO;
        if (fueraDeRango) {
          IO.println(
              "Error. El número tiene que estar entre " + MIN_NUMERO + " y " + MAX_NUMERO + ". Vuelve a intentarlo");
        }
      } while (fueraDeRango);

      // Si no ha acertado, indicamos si el número secreto es mayor o menor
      if (numeroSecreto != numIntroducido) {
        if (numeroSecreto < numIntroducido) {
          IO.println("El número es menor que " + numIntroducido);
        } else {
          IO.println("El número es mayor que " + numIntroducido);
        }
      }
    } while (numeroSecreto != numIntroducido && intento < MAX_INTENTOS);

    // Mostramos el resultado de la partida: acierto o intentos agotados
    if (numeroSecreto == numIntroducido) {
      IO.println("Has acertado en " + intento + " intentos. El número era " + numeroSecreto);
    } else {
      IO.println(
          "Has alcanzado " + MAX_INTENTOS + " intentos. El número era " + numeroSecreto + ". Partida finalizada.");
    }

    // Preguntamos si quiere jugar otra partida
    jugar = IO.readln("¿Quieres jugar otra partida (s/n)?: ");
  } while (jugar.equalsIgnoreCase("s"));

  // Nos despedimos del usuario
  IO.println("Me he divertido mucho. Vuelve cuando quieras");
}