agenda = {}
opcion = ""

while opcion != "0":
    print("1. Guardar  2. Buscar  3. Borrar  0. Salir")
    opcion = input("Opción: ")

    if opcion == "1":
        nombre = input("Nombre: ")
        agenda[nombre] = input("Teléfono: ")
    elif opcion == "2":
        nombre = input("Nombre: ")
        print(agenda.get(nombre, "No está"))
    elif opcion == "3":
        nombre = input("Nombre: ")
        if nombre in agenda:
            del agenda[nombre]
            print("Borrado")
        else:
            print("No está")
