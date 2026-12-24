public class Cancion implements Reproducible {

  private final String nombre;
  private final String artista;
  private final int segundos;

  public Cancion(String nombre, String artista, int segundos) {
    this.nombre = nombre;
    this.artista = artista;
    this.segundos = segundos;
  }

  @Override
  public int getDuracion() {
    return segundos;
  }

  @Override
  public String getTitulo() {
    return nombre + " · " + artista;
  }
}
