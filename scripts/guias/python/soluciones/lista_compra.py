precios = {"pan": 1.2, "leche": 0.95, "huevos": 2.4, "café": 3.1}
compra = {"pan": 2, "leche": 6, "queso": 1}

total = 0
for producto, cantidad in compra.items():
    if producto in precios:
        total += precios[producto] * cantidad
    else:
        print(f"No hay {producto}")

print(f"Total: {total:.2f} €")
