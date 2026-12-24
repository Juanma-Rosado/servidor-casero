void main() {
  // Creo una constante para pasar de horas a minutos (1 hora = 60 minutos)
  final int HORAS_A_MINUTOS = 60;

  // Imprimimos la cabecera
  IO.println("CALCULADORA DE VIAJES");
  IO.println();


  // Pedimos la distancia total del viaje
  double distanciaTotal = Double.parseDouble(IO.readln("Introduzca la distancia total del viaje (km): "));

  // Pedimos el precio del combustible por litros
  double precioCombustible = Double.parseDouble(IO.readln("Introduzca el precio del combustible por litro (euros): "));

  // Pedimos el consumo del vehiculo en litros por cada 100 km
  double consumoVehiculo = Double.parseDouble(IO.readln("Introduzca el consumo del vehiculo (litros por cada 100 km): "));

  // Pedimos la velocidad media del vehiculo en km/h
  int velocidadMedia = Integer.parseInt(IO.readln("Introduzca la velocidad media del vehiculo (km/h): "));

  // Pedimos el número de pasajeros del vehículo, incluyendo al conductor
  int numeroPasajeros = Integer.parseInt(IO.readln("Introduzca el número de pasajeros del vehículo, incluyendo al conductor: "));


  // Calculamos el tiempo estimado de viaje en horas y minutos
  double tiempoEstimadoViajeHorasYMinutos = distanciaTotal / velocidadMedia;
  int tiempoEstimadoHoras = (int) (tiempoEstimadoViajeHorasYMinutos);
  double tiempoEstimadoMinutos = (tiempoEstimadoViajeHorasYMinutos * HORAS_A_MINUTOS) - (tiempoEstimadoHoras * HORAS_A_MINUTOS);
  int tiempoEstimadoMinutosInt = (int) (tiempoEstimadoMinutos);

  // Calculamos el combustible necesario (en litros)
  double combustibleNecesario = (distanciaTotal / 100) * consumoVehiculo;

  // Calculamos el coste total del combustible, en euros
  double costeTotalCombustible = combustibleNecesario * precioCombustible;

  // Calculamos el coste por pasajero, en euros
  double costePorPasajero = costeTotalCombustible / numeroPasajeros;

  // Calculamos si ha sido rentable el viaje
  boolean viajeRentable = costePorPasajero <= 15;

  // Calculamos si el viaje ha sido largo y caro
  boolean viajeLargoYCaro = (tiempoEstimadoViajeHorasYMinutos > 4) && (costePorPasajero > 20);


  // Imprimimos la cabecera de resultados
  IO.println("==================================================");
  IO.println("RESULTADOS");
  IO.println("==================================================");

  // Imprimo el tiempo estimado
  IO.println("Tiempo estimado: " + tiempoEstimadoHoras + " horas y " + tiempoEstimadoMinutosInt + " minutos");

  // Imprimo el combustible necesario
  IO.println("Combustible necesario: " + combustibleNecesario + " litros");

  // Imprimo el total del combustible
  IO.println("Coste total del combustible: " + costeTotalCombustible + " euros");

  // Imprimo el coste por pasajero
  IO.println("Coste por pasajero: " + costePorPasajero + " euros");

  // Imprimo si el viaje ha sido rentable o no
  IO.println("¿Ha sido el viaje rentable?: " + viajeRentable);

  // Imprimo si el viaje ha sido largo y caro
  IO.println("¿Ha sido el viaje largo y caro?: " + viajeLargoYCaro);

  // Imprimo el fin del programa
  IO.println("FIN DEL PROGRAMA");
}