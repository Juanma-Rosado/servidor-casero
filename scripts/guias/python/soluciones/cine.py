edad = int(input("Edad: "))
dia = input("Día de la semana: ").lower()

if edad < 4:
    precio = 0
elif edad <= 12 or edad >= 65:
    precio = 5.50
else:
    precio = 8

# El descuento es para todos, así que va en otro if
if dia == "miércoles":
    precio = precio / 2

print(f"La entrada cuesta {precio:.2f} €")
