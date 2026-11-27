class ContaBancaria:
    def __init__(self, titular, saldo):
        self.titular = titular
        self.saldo = saldo


class ContaPoupanca(ContaBancaria):
    def __init__(self, titular, saldo, taxa_rendimento):
        super().__init__(titular, saldo)
        self.taxa_rendimento = taxa_rendimento

    def render_juros(self):
        self.saldo += self.saldo * self.taxa_rendimento


# Teste rápido
poupanca = ContaPoupanca("Millena", 1000.00, 0.05)  # 5% de rendimento
poupanca.render_juros()
print(f"Titular: {poupanca.titular} | Saldo após juros: R$ {poupanca.saldo:.2f}")
