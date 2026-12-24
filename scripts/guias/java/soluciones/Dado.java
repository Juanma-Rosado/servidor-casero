import java.util.Random;

public class Dado {

  // El mismo generador sirve para todos los dados
  private static final Random GENERADOR = new Random();

  private final int caras;
  private int tiradas;

  // Crea un dado con las caras indicadas. Tiene que tener dos por lo menos
  public Dado(int caras) {
    if (caras < 2) {
      throw new IllegalArgumentException("Un dado necesita dos caras o más");
    }
    this.caras = caras;
    tiradas = 0;
  }

  // Crea un dado normal, de seis caras
  public Dado() {
    this(6);
  }

  // Tira el dado y devuelve un número entre 1 y el número de caras
  public int tirar() {
    tiradas++;
    return GENERADOR.nextInt(1, caras + 1);
  }

  public int getTiradas() {
    return tiradas;
  }
}
