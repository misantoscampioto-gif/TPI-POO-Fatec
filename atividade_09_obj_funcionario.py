import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from Bloco_01_Classes.atividade_04_funcionario import Funcionario

# Instanciando um funcionário
func1 = Funcionario(nome="Carlos Silva", cargo="Desenvolvedor Júnior", salario=3500.00)
print(f"Antes da promoção -> Cargo: {func1.cargo} | Salário: R$ {func1.salario:.2f}")

# Promovendo o funcionário
func1.promover(novo_cargo="Desenvolvedor Pleno", novo_salario=5800.00)

# Exibindo o cargo e salário atualizados
print(f"Após a promoção  -> Cargo: {func1.cargo} | Salário: R$ {func1.salario:.2f}")
