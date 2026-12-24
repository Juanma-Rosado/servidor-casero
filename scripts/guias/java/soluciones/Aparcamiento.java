public class Aparcamiento {

  private final int plazas;
  private int ocupadas;

  // Crea un aparcamiento vacío
  public Aparcamiento(int plazas) {
    if (plazas <= 0) {
      throw new IllegalArgumentException("Tiene que haber alguna plaza");
    }
    this.plazas = plazas;
    ocupadas = 0;
  }

  // Entra un coche. Si está lleno, lanza la excepción y no cambia nada
  public void entrar() throws AparcamientoCompletoException {
    if (ocupadas == plazas) {
      throw new AparcamientoCompletoException();
    }
    ocupadas++;
  }

  // Sale un coche, si hay alguno
  public void salir() {
    if (ocupadas == 0) {
      throw new IllegalStateException("No hay coches dentro");
    }
    ocupadas--;
  }

  public int getLibres() {
    return plazas - ocupadas;
  }
}
