precio = float(input("Precio sin IVA: "))

iva = precio * 21 / 100
total = precio + iva

print(f"IVA:   {iva:8.2f} €")
print(f"Total: {total:8.2f} €")
