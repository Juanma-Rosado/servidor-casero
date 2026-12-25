def pedir_entero(mensaje):
    while True:
        try:
            return int(input(mensaje))
        except ValueError:
            print("Tiene que ser un número entero")


edad = pedir_entero("Edad: ")
print(f"El año que viene cumples {edad + 1}")
