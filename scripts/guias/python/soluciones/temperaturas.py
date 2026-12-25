def a_fahrenheit(celsius):
    return celsius * 9 / 5 + 32


def a_celsius(fahrenheit):
    return (fahrenheit - 32) * 5 / 9


grados = float(input("Grados: "))
unidad = input("¿Celsius o Fahrenheit? (c/f): ")

if unidad == "c":
    print(f"{grados} °C son {a_fahrenheit(grados):.1f} °F")
else:
    print(f"{grados} °F son {a_celsius(grados):.1f} °C")
