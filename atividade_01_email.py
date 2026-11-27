class Email:
    def __init__(self, remetente, destinatario, assunto):
        self.remetente = remetente
        self.destinatario = destinatario
        self.assunto = assunto

    def enviar(self):
        return (
            f"--- E-mail Enviado ---\n"
            f"De: {self.remetente}\n"
            f"Para: {self.destinatario}\n"
            f"Assunto: {self.assunto}\n"
            f"Status: Enviado com sucesso!"
        )
