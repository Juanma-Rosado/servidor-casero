public class Patinete {

  private static final int BATERIA_MINIMA = 10;

  private final String codigo;
  private int bateria;
  private boolean alquilado;

  public Patinete(String codigo, int bateria) {
    this.codigo = codigo;
    this.bateria = bateria;
    alquilado = false;
  }

  // Devuelve false si no se puede alquilar
  public boolean alquilar() {
    if (alquilado || bateria < BATERIA_MINIMA) {
      return false;
    }
    alquilado = true;
    return true;
  }

  public void devolver() {
    alquilado = false;
  }

  // La batería nunca pasa del 100 %
  public void cargar(int cantidad) {
    bateria = Math.min(bateria + cantidad, 100);
  }

  public int getBateria() {
    return bateria;
  }
}
