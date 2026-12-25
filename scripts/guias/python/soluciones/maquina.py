class Maquina:
    def __init__(self):
        self.productos = {}
        self.caja = 0

    def rellenar(self, nombre, precio, cantidad):
        self.productos[nombre] = {"precio": precio, "quedan": cantidad}

    def comprar(self, nombre, dinero):
        if nombre not in self.productos:
            raise ValueError(f"No vendo {nombre}")
        producto = self.productos[nombre]
        if producto["quedan"] == 0:
            raise ValueError(f"No queda {nombre}")
        if dinero < producto["precio"]:
            raise ValueError(f"Faltan {producto['precio'] - dinero:.2f} €")
        producto["quedan"] -= 1
        self.caja += producto["precio"]
        return dinero - producto["precio"]


maquina = Maquina()
maquina.rellenar("agua", 0.8, 1)
maquina.rellenar("zumo", 1.5, 5)

for nombre, dinero in [("agua", 1), ("agua", 1), ("zumo", 1), ("café", 2)]:
    try:
        cambio = maquina.comprar(nombre, dinero)
        print(f"{nombre}: cambio {cambio:.2f} €")
    except ValueError as error:
        print(error)

print(f"En la caja hay {maquina.caja:.2f} €")
