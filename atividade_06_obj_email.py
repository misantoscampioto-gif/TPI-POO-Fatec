import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from Bloco_01_Classes.atividade_01_email import Email

# Instanciando um objeto da classe Email
meu_email = Email(
    remetente="millena@fatec.sp.gov.br",
    destinatario="waldinelly.costa@fatec.sp.gov.br",
    assunto="Entrega da Lista de POO - TPI"
)

# Chamando o método enviar() e exibindo o resultado
resultado = meu_email.enviar()
print(resultado)
