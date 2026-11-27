class LivroBiblioteca:
    def __init__(self, titulo, autor):
        self.titulo = titulo
        self.autor = autor
        self.disponivel = True  # Inicia sempre como True conforme pedido

    def emprestar(self):
        if self.disponivel:
            self.disponivel = False
            print(f"O livro '{self.titulo}' foi emprestado com sucesso!")
        else:
            print(f"Aviso: O livro '{self.titulo}' já está emprestado no momento.")
