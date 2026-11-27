class Forma:
    def calcular_area(self):
        return 0


class Quadrado(Forma):
    def __init__(self, lado):
        self.lado = lado

    def calcular_area(self):
        return self.lado ** 2


class Triangulo(Forma):
    def __init__(self, base, altura):
        self.base = base
        self.altura = altura

    def calcular_area(self):
        return (self.base * self.altura) / 2


# Teste rápido
quad = Quadrado(5)
tri = Triangulo(6, 4)
print(f"Área do Quadrado: {quad.calcular_area()}")
print(f"Área do Triângulo: {tri.calcular_area()}")
