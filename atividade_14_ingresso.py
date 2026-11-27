class Ingresso:
    def __init__(self, valor):
        self.valor = valor


class IngressoVIP(Ingresso):
    def __init__(self, valor, adicional_vip):
        super().__init__(valor)
        self.adicional_vip = adicional_vip

    def valor_total(self):
        return self.valor + self.adicional_vip


# Teste rápido
vip = IngressoVIP(120.00, 80.00)
print(f"Valor total do Ingresso VIP: R$ {vip.valor_total():.2f}")
