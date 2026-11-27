import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from Bloco_01_Classes.atividade_03_smartphone import Smartphone

# Instanciando um objeto Smartphone
meu_celular = Smartphone(marca="Samsung", modelo="Galaxy S24", capacidade_bateria=4000)

# Simulando o carregamento por 45 minutos
meu_celular.carregar(45)
