class Usuario:
    def __init__(self, username, email):
        self.username = username
        self.email = email


class Administrador(Usuario):
    def __init__(self, username, email, nivel_acesso):
        super().__init__(username, email)
        self.nivel_acesso = nivel_acesso

    def banir_usuario(self, usuario_alvo):
        print(f"O administrador '{self.username}' (Nível {self.nivel_acesso}) baniu o usuário '{usuario_alvo.username}'.")


# Teste rápido
user_comum = Usuario("joao123", "joao@email.com")
admin = Administrador("millena_admin", "millena@fatec.sp.gov.br", "Total")
admin.banir_usuario(user_comum)
