import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from Bloco_01_Classes.atividade_05_livro_biblioteca import LivroBiblioteca

# Instanciando um livro
livro1 = LivroBiblioteca(titulo="Clean Code", autor="Robert C. Martin")

# Primeira tentativa de empréstimo (deve dar certo)
livro1.emprestar()

# Segunda tentativa de empréstimo (deve avisar que já está emprestado)
livro1.emprestar()
