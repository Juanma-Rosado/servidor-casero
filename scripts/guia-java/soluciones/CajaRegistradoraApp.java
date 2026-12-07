void main() {
  // Cantidad mínima y máxima de productos
  final int MIN_PRODUCTOS = 1;
  final int MAX_PRODUCTOS = 10;
  // Límite del importe a partir del cual se aplica el descuento inferior
  final double LIMITE_INFERIOR_DESCUENTO = 20;
  // Límite del importe a partir del cual se aplica el descuento superior
  final double LIMITE_SUPERIOR_DESCUENTO = 100;
  // Porcentaje de descuento para la banda inferior
  final double PORCENTAJE_DESCUENTO_INFERIOR = 0.05;
  // Porcentaje de descuento para la banda superior
  final double PORCENTAJE_DESCUENTO_SUPERIOR = 0.10;

  // Imprimimos la cabecera
  IO.println("CAJA REGISTRADORA");

  // Solicitamos la cantidad de productos a comprar (entre 1 y 10)
  // Se pide hasta que el dato sea un entero dentro del rango
  int cantidadProductos = 0;
  boolean valorCorrecto = false;
  while (!valorCorrecto) {
    try {
      cantidadProductos = Integer
          .parseInt(IO.readln("Introduzca la cantidad de productos a comprar (entero mayor que cero): "));
      // Si está en rango terminamos. Si no, mensaje y volvemos a pedir
      if (cantidadProductos >= MIN_PRODUCTOS && cantidadProductos <= MAX_PRODUCTOS) {
        valorCorrecto = true;
      } else {
        IO.println("La cantidad de productos introducida debe estar entre 1 y 10.");
        IO.println("Inténtelo de nuevo");
      }
    } catch (NumberFormatException e) {
      IO.println("El dato introducido no es un número válido. Inténtelo de nuevo");
    }
  }

  // Iniciamos el total a cero
  double total = 0.0;

  // Para cada producto solicitamos su precio
  for (int i = 1; i <= cantidadProductos; i++) {
    double precio = 0.0;
    // Reiniciamos la bandera para cada producto
    valorCorrecto = false;
    while (!valorCorrecto) {
      try {
        precio = Double.parseDouble(IO.readln("Introduzca el precio del producto " + i + " (mayor que cero): "));
        // Si el precio es mayor que cero terminamos. Si no, mensaje y volvemos a pedir
        if (precio > 0) {
          valorCorrecto = true;
        } else {
          IO.println("El precio introducido no es superior a cero. Inténtelo de nuevo");
        }
      } catch (NumberFormatException e) {
        IO.println("El dato introducido no es un número válido. Inténtelo de nuevo");
      }
    }
    // Añadimos el precio al total
    total += precio;
  }

  // Aquí ya tenemos el importe total de la compra
  IO.println("El importe de la compra es de: " + total);

  // Calculamos el porcentaje de descuento según el importe
  double porcentaje = 0;
  if (total >= LIMITE_SUPERIOR_DESCUENTO) {
    porcentaje = PORCENTAJE_DESCUENTO_SUPERIOR;
  } else if (total >= LIMITE_INFERIOR_DESCUENTO) {
    porcentaje = PORCENTAJE_DESCUENTO_INFERIOR;
  }

  // Calculamos el descuento en euros. Inicialmente es cero (sin descuento)
  double descuento = 0;
  if (porcentaje == 0) {
    // No se aplica descuento
    IO.println("La compra no tiene descuento");
  } else {
    // Se aplica descuento: lo calculamos y lo mostramos
    descuento = total * porcentaje;
    IO.println("La compra tiene un descuento del " + (porcentaje * 100) + "% que es de " + descuento);
  }

  // Por último mostramos el importe final tras el posible descuento
  IO.println("El importe total de la compra es de: " + (total - descuento));
}