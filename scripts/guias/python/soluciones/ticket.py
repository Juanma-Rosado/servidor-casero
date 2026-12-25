total = 0
articulos = 0
mas_caro = 0

precio = float(input("Precio (0 para acabar): "))
while precio != 0:
    total += precio
    articulos += 1
    if precio > mas_caro:
        mas_caro = precio
    precio = float(input("Precio (0 para acabar): "))

print(f"{articulos} artículos: {total:.2f} €")
print(f"El más caro cuesta {mas_caro:.2f} €")
