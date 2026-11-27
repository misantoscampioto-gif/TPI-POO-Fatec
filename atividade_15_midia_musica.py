class Midia:
    def __init__(self, titulo, duracao):
        self.titulo = titulo
        self.duracao = duracao


class Musica(Midia):
    def __init__(self, titulo, duracao, artista):
        super().__init__(titulo, duracao)
        self.artista = artista

    def tocar(self):
        print(f"Tocando agora: '{self.titulo}' - {self.artista} ({self.duracao})")


# Teste rápido
faixa = Musica("Bohemian Rhapsody", "5:55", "Queen")
faixa.tocar()
