public class Botella {

  // Cuántas botellas se han creado. Es de la clase, no de cada botella
  private static int botellasCreadas = 0;

  // La capacidad no cambia nunca. El contenido sí
  private final int capacidad;
  private int contenido;

  // Crea una botella vacía. La capacidad va en mililitros
  public Botella(int capacidad) {
    if (capacidad <= 0) {
      throw new IllegalArgumentException("La capacidad tiene que ser mayor que cero");
    }
    this.capacidad = capacidad;
    contenido = 0;
    botellasCreadas++;
  }

  // Crea una botella vacía de medio litro
  public Botella() {
    this(500);
  }

  public int getCapacidad() {
    return capacidad;
  }

  public int getContenido() {
    return contenido;
  }

  public static int getBotellasCreadas() {
    return botellasCreadas;
  }

  // Llena la botella hasta arriba
  public void llenar() {
    contenido = capacidad;
  }

  // Quita de la botella los mililitros que se beben
  public void beber(int mililitros) {
    if (mililitros < 0) {
      throw new IllegalArgumentException("No se puede beber una cantidad negativa");
    }
    if (mililitros > contenido) {
      throw new ContenidoInsuficienteException("Solo quedan " + contenido + " ml");
    }
    contenido -= mililitros;
  }

  // Dos botellas son iguales si tienen la misma capacidad y el mismo contenido
  @Override
  public boolean equals(Object objeto) {
    if (!(objeto instanceof Botella)) {
      return false;
    }
    Botella otra = (Botella) objeto;
    return capacidad == otra.capacidad && contenido == otra.contenido;
  }

  @Override
  public String toString() {
    return "Botella de " + capacidad + " ml con " + contenido + " ml";
  }
}
