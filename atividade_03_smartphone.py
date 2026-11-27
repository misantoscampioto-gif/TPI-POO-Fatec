class Smartphone:
    def __init__(self, marca, modelo, capacidade_bateria):
        self.marca = marca
        self.modelo = modelo
        self.capacidade_bateria = capacidade_bateria

    def carregar(self, minutos):
        print(f"O smartphone {self.marca} {self.modelo} ({self.capacidade_bateria}mAh) está carregando por {minutos} minutos.")
