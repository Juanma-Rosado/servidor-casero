public class BilletePreferente extends Billete {

  private static final double SUPLEMENTO = 12;

  public BilletePreferente(String destino, double precioBase) {
    super(destino, precioBase);
  }

  @Override
  public double getPrecio() {
    return super.getPrecio() + SUPLEMENTO;
  }
}
