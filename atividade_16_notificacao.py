class Notificacao:
    def enviar(self):
        print("Enviando notificação genérica...")


class NotificacaoEmail(Notificacao):
    def enviar(self):
        print("Enviando notificação por E-mail: Você tem uma nova mensagem na caixa de entrada!")


class NotificacaoSMS(Notificacao):
    def enviar(self):
        print("Enviando notificação por SMS: Código de verificação 4829.")


# Teste rápido
notificacoes = [NotificacaoEmail(), NotificacaoSMS()]
for item in notificacoes:
    item.enviar()
