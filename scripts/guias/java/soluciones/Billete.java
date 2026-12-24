public class Billete {

  private final String destino;
  private final double precioBase;

  public Billete(String destino, double precioBase) {
    if (precioBase < 0) {
      throw new IllegalArgumentException("El precio no puede ser negativo");
    }
    this.destino = destino;
    this.precioBase = precioBase;
  }

  public double getPrecio() {
    return precioBase;
  }

  @Override
  public String toString() {
    return destino + ": " + String.format("%.2f", getPrecio()) + " €";
  }
}
