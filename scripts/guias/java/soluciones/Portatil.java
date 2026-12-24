public class Portatil extends Equipo implements Transportable {

  private final int horasBateria;
  private final double peso;

  public Portatil(String numeroSerie, String marca, int horasBateria, double peso) {
    // Lo común lo prepara el constructor de Equipo
    super(numeroSerie, marca);
    this.horasBateria = horasBateria;
    this.peso = peso;
  }

  public int getHorasBateria() {
    return horasBateria;
  }

  // Lo mismo que cualquier equipo, y además la batería
  @Override
  public String describir() {
    return super.describir() + ", " + horasBateria + " h de batería";
  }

  @Override
  public double getPeso() {
    return peso;
  }
}
