class Instrumento:
    def tocar(self):
        print("Tocando um som genérico...")


class Violao(Instrumento):
    def tocar(self):
        print("Violão: Dedilhando acordes acústicos suaves...")


class Bateria(Instrumento):
    def tocar(self):
        print("Bateria: Marcando o ritmo com bumbo, caixa e pratos!")


# Teste rápido
banda = [Violao(), Bateria()]
for instrumento in banda:
    instrumento.tocar()
