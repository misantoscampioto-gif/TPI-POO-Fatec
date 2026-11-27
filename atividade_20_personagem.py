class Personagem:
    def atacar(self):
        print("O personagem realiza um ataque básico.")


class Guerreiro(Personagem):
    def atacar(self):
        print("Guerreiro: Golpeia com sua espada pesada causando dano físico!")


class Mago(Personagem):
    def atacar(self):
        print("Mago: Lança uma bola de fogo arcana causando dano mágico!")


# Teste rápido
grupo = [Guerreiro(), Mago()]
for heroi in grupo:
    heroi.atacar()
