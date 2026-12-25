public class Envio implements Localizable {

  private static final double PRECIO_FIJO = 3;

  private final String codigo;
  private final double peso;
  // Vale null mientras el envío está en el almacén
  private Furgoneta furgoneta;

  public Envio(String codigo, double peso) {
    this.codigo = codigo;
    this.peso = peso;
  }

  public void cargarEn(Furgoneta furgoneta) {
    this.furgoneta = furgoneta;
  }

  // 3 € fijos y 1 € por kilo
  public double calcularPrecio() {
    return PRECIO_FIJO + peso;
  }

  // Un envío está donde esté su furgoneta
  @Override
  public String obtenerPosicion() {
    if (furgoneta == null) {
      return "almacén";
    }
    return furgoneta.obtenerPosicion();
  }
}
