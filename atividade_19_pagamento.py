class Pagamento:
    def processar(self, valor):
        print(f"Processando pagamento de R$ {valor:.2f}...")


class CartaoCredito(Pagamento):
    def processar(self, valor):
        print(f"Cartão de Crédito: Pagamento de R$ {valor:.2f} aprovado e sujeito a fechamento da fatura.")


class Pix(Pagamento):
    def processar(self, valor):
        print(f"Pix: Transferência instantânea de R$ {valor:.2f} concluída com sucesso!")


# Teste rápido
pag1 = CartaoCredito()
pag2 = Pix()

pag1.processar(250.00)
pag2.processar(89.90)
