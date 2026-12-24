void main() {
  // Imprimimos la cabecera
  IO.println("SOLICITUD CONTRASEÑA");

  // Creamos la constante contraseña
  final String CONTRASENA = "javamola";

  // Inicializamos las variables
  String contrasenaIntroducida;
  int intento = 0;

  do {
    // Solicitamos la contraseña
    contrasenaIntroducida = IO.readln("Introduce la contraseña: ");
    intento++;
    if (!contrasenaIntroducida.equals(CONTRASENA)) {
      IO.println("La contraseña no es correcta. Inténtelo de nuevo");
    }
  } while (!contrasenaIntroducida.equals(CONTRASENA));
  IO.println("Has necesitado " + intento + " intentos para introducir correctamente la contraseña");
}