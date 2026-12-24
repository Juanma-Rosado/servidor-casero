public class Podcast implements Reproducible {

  private final String programa;
  private final int episodio;
  private final int minutos;

  public Podcast(String programa, int episodio, int minutos) {
    this.programa = programa;
    this.episodio = episodio;
    this.minutos = minutos;
  }

  @Override
  public int getDuracion() {
    return minutos * 60;
  }

  @Override
  public String getTitulo() {
    return programa + ", episodio " + episodio;
  }
}
