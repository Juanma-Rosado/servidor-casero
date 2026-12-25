public class Furgoneta implements Localizable {

  private final String matricula;
  private String posicion;

  public Furgoneta(String matricula) {
    this.matricula = matricula;
    posicion = "almacén";
  }

  public void moverA(String nuevaPosicion) {
    posicion = nuevaPosicion;
  }

  @Override
  public String obtenerPosicion() {
    return posicion;
  }
}
