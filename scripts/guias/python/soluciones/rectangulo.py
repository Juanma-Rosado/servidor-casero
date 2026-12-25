class Rectangulo:
    def __init__(self, ancho, alto):
        self.ancho = ancho
        self.alto = alto

    def area(self):
        return self.ancho * self.alto

    def es_cuadrado(self):
        return self.ancho == self.alto


pantalla = Rectangulo(48, 27)
print(pantalla.area())
print(pantalla.es_cuadrado())
