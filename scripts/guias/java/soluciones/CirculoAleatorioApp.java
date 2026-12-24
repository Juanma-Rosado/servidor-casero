import java.util.Random;

void main() {
  // Imprimimos la cabecera
  IO.println("MANIPULACIÓN DE CÍRCULOS");

  // Solicitamos el limite minimo y maximo
  double limiteMin = Double.parseDouble(IO.readln("Introduzca el límite mínimo del radio: "));
  double limiteMax = Double.parseDouble(IO.readln("Introduzca el límite máximo del radio (mayor que el anterior): "));

  // Calculamos la longitud del radio al azar, entre los dos límites
  Random aleatorio = new Random();
  double radio = aleatorio.nextDouble(limiteMin, limiteMax);
  IO.println("La longitud del radio obtenida al azar es de: " + radio);

  // Calculamos el area y el perimetro con la constante PI de la clase Math
  double area = Math.PI * Math.pow(radio, 2);
  double perimetro = 2 * Math.PI * radio;
  IO.println("El área del círculo vale " + area + " y el perímetro vale " + perimetro);

  // Solicitamos un valor real de escala
  double escala = Double.parseDouble(IO.readln("Introduzca el factor por el que quiere ampliar (mayor que 1) o reducir (menor que 1) el círculo: "));

  // Escalamos el circulo y volvemos a calcular
  double radioEscalado = radio * escala;
  double areaEscalado = Math.PI * Math.pow(radioEscalado, 2);
  double perimetroEscalado = 2 * Math.PI * radioEscalado;
  IO.println("Después del escalado, el área del círculo vale " + areaEscalado + " y el perímetro " + perimetroEscalado);

  // Sumamos el area y el perimetro e imprimimos
  IO.println("La suma de área y perímetro es " + (areaEscalado + perimetroEscalado));
}
