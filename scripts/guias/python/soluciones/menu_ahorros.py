def menu():
    print("1. Meter dinero")
    print("2. Sacar dinero")
    print("0. Salir")
    return input("Opción: ")


def meter(saldo, cantidad):
    return saldo + cantidad


def sacar(saldo, cantidad):
    if cantidad > saldo:
        print("No hay tanto")
        return saldo
    return saldo - cantidad


saldo = 0
opcion = menu()

while opcion != "0":
    if opcion == "1":
        cantidad = float(input("¿Cuánto metes? "))
        saldo = meter(saldo, cantidad)
    elif opcion == "2":
        cantidad = float(input("¿Cuánto sacas? "))
        saldo = sacar(saldo, cantidad)
    else:
        print("Esa opción no está")
    print(f"Hay {saldo:.2f} €")
    opcion = menu()
