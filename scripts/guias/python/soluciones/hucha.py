class Hucha:
    def __init__(self, objetivo):
        self.objetivo = objetivo
        self.dinero = 0

    def meter(self, cantidad):
        if cantidad <= 0:
            raise ValueError("Hay que meter algo")
        self.dinero += cantidad

    def falta(self):
        return max(0, self.objetivo - self.dinero)

    def __str__(self):
        return f"{self.dinero} € de {self.objetivo} €"


bici = Hucha(300)
bici.meter(120)
bici.meter(50)
print(bici)
print(f"Faltan {bici.falta()} €")
