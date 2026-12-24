public class Marcador {

  private final String local;
  private final String visitante;
  private int golesLocal;
  private int golesVisitante;

  // Crea un marcador que empieza 0 a 0
  public Marcador(String local, String visitante) {
    this.local = local;
    this.visitante = visitante;
    golesLocal = 0;
    golesVisitante = 0;
  }

  public void marcaLocal() {
    golesLocal++;
  }

  public void marcaVisitante() {
    golesVisitante++;
  }

  // Devuelve el nombre del que va ganando o "Empate"
  public String getGanador() {
    if (golesLocal > golesVisitante) {
      return local;
    } else if (golesVisitante > golesLocal) {
      return visitante;
    } else {
      return "Empate";
    }
  }

  @Override
  public String toString() {
    return local + " " + golesLocal + " - " + golesVisitante + " " + visitante;
  }
}
