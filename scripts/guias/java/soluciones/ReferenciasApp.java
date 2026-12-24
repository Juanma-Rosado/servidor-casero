import java.awt.Point;

void main() {
  // Creo dos puntos con las mismas coordenadas
  Point punto1 = new Point(2, 3);
  Point punto2 = new Point(2, 3);

  // Son dos objetos distintos aunque tengan los mismos datos
  IO.println("punto1 = (" + punto1.x + ", " + punto1.y + ")");
  IO.println("punto2 = (" + punto2.x + ", " + punto2.y + ")");
  IO.println("¿punto1 y punto2 son el mismo objeto?: " + (punto1 == punto2));
  IO.println("¿Tienen los mismos datos?: " + punto1.equals(punto2));
  IO.println();

  // punto3 no es un objeto nuevo: copia la referencia de punto1
  Point punto3 = punto1;

  // Cambio la x a través de punto3
  punto3.x = 10;

  // El cambio también se ve desde punto1, porque los dos nombres apuntan al mismo objeto
  IO.println("punto1 = (" + punto1.x + ", " + punto1.y + ")");
  IO.println("punto3 = (" + punto3.x + ", " + punto3.y + ")");
  IO.println("¿punto1 y punto3 son el mismo objeto?: " + (punto1 == punto3));
  IO.println();

  // Si una referencia vale null, no apunta a ningún objeto
  punto3 = null;
  IO.println("punto1 sigue existiendo: (" + punto1.x + ", " + punto1.y + ")");

  // Esta línea lanza NullPointerException y el programa termina aquí
  IO.println("punto3 = (" + punto3.x + ", " + punto3.y + ")");
}
