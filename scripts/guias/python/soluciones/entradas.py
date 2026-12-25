class Entrada:
    def __init__(self, evento, precio):
        self.evento = evento
        self.precio = precio

    def precio_final(self):
        return self.precio

    def __str__(self):
        return f"{self.evento}: {self.precio_final():.2f} €"


class EntradaJoven(Entrada):
    def __init__(self, evento, precio, edad):
        super().__init__(evento, precio)
        self.edad = edad

    def precio_final(self):
        if self.edad < 26:
            return self.precio * 0.8
        return self.precio


print(Entrada("Concierto", 30))
print(EntradaJoven("Concierto", 30, 19))
