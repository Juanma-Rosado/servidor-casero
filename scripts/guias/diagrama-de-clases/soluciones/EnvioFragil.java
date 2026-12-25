public class EnvioFragil extends Envio {

  private final double valorSeguro;

  public EnvioFragil(String codigo, double peso, double valorSeguro) {
    super(codigo, peso);
    this.valorSeguro = valorSeguro;
  }

  // El seguro cuesta un 2 % de lo que vale el envío
  @Override
  public double calcularPrecio() {
    return super.calcularPrecio() + valorSeguro * 0.02;
  }
}
