import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from Bloco_01_Classes.atividade_02_produto import Produto

# Instanciando um objeto Produto
produto1 = Produto(nome="Notebook Gamer", preco=4500.00, quantidade_estoque=3)

# Calculando e exibindo o valor total do estoque
total = produto1.valor_total_estoque()
print(f"Produto: {produto1.nome}")
print(f"Valor total em estoque: R$ {total:.2f}")
