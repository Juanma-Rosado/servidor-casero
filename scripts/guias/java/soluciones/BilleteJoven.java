public class BilleteJoven extends Billete {

  private static final double DESCUENTO = 0.25;

  public BilleteJoven(String destino, double precioBase) {
    super(destino, precioBase);
  }

  @Override
  public double getPrecio() {
    return super.getPrecio() * (1 - DESCUENTO);
  }
}
