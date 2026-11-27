class Veiculo:
    def __init__(self, marca, ano):
        self.marca = marca
        self.ano = ano


class Moto(Veiculo):
    def __init__(self, marca, ano, cilindradas):
        super().__init__(marca, ano)
        self.cilindradas = cilindradas

    def exibir_dados(self):
        print(f"Moto: {self.marca} | Ano: {self.ano} | Cilindradas: {self.cilindradas}cc")


# Teste rápido
minha_moto = Moto("Honda", 2024, 300)
minha_moto.exibir_dados()
