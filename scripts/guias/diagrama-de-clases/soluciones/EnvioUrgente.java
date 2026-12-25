public class EnvioUrgente extends Envio {

  private static final double SUPLEMENTO = 5;

  private final int horaLimite;

  public EnvioUrgente(String codigo, double peso, int horaLimite) {
    super(codigo, peso);
    this.horaLimite = horaLimite;
  }

  @Override
  public double calcularPrecio() {
    return super.calcularPrecio() + SUPLEMENTO;
  }
}
