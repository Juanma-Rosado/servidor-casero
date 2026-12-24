public class Equipo {

  private final String numeroSerie;
  private final String marca;

  public Equipo(String numeroSerie, String marca) {
    this.numeroSerie = numeroSerie;
    this.marca = marca;
  }

  public String getNumeroSerie() {
    return numeroSerie;
  }

  public String getMarca() {
    return marca;
  }

  // Lo que se imprime en la etiqueta del equipo
  public String describir() {
    return marca + ", n.º " + numeroSerie;
  }
}
