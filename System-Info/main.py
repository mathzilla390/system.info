# ==========================================
# SYSTEM INFO - INVENTÁRIO DE COMPUTADOR
# Autor: Matheus Lima 
# Descrição: Coleta informações do computador
# Versão: 1.0
# ==========================================

# ==================================
# SYSTEM INFO - MAIN
# ==================================

# 1. Importar funções dos módulos

from modules.system import obter_informacoes_sistema
from modules.hardware import obter_informacoes_hardware
from modules.network import obter_informacoes_rede


# 2. Reunir informações

def coletar_inventario():

    sistema = obter_informacoes_sistema()
    hardware = obter_informacoes_hardware()
    rede = obter_informacoes_rede()

    inventario = {
        "Sistema": sistema,
        "Hardware": hardware,
        "Rede": rede
    }

    return inventario


# 3. Apresentar informações

def apresentar_inventario(dados, nivel=0):

    for chave, valor in dados.items():

        espacos = "    " * nivel

        if isinstance(valor, dict):

            print(f"\n{espacos}{chave}:")
            apresentar_inventario(valor, nivel + 1)

        elif isinstance(valor, list):

            print(f"{espacos}{chave}:")

            for item in valor:
                print(f"{espacos}    - {item}")

        else:

            print(f"{espacos}{chave}: {valor}")


# 4. Executar programa

if __name__ == "__main__":

    inventario = coletar_inventario()

    print("\n==================================")
    print("       INVENTÁRIO DO COMPUTADOR")
    print("==================================\n")

    apresentar_inventario(inventario)
