
# ==================================
# HARDWARE INFO
# ==================================

# 1. Importar bibliotecas necessárias

import platform
import psutil

# 2. Obter informações da CPU

def obter_informacoes_cpu():
    # Nome do processador
    nome_do_processador = platform.processor()
    # Quantidade de núcleos físicos
    qntd_de_nucleos = psutil.cpu_count(logical=False)
    # Quantidade de núcleos lógicos
    qntd_nucleos_log = psutil.cpu_count(logical=True)
    # Porcentagem de utilização da CPU
    uso_da_cpu = psutil.cpu_percent()
    # Retornar informações coletadas

    print("|    informações do processador:    |")
    print("| --------------------------------- |")
    print(f"| nome do processador: {nome_do_processador}       ")
    print(f"| quantidade de núcleos: {qntd_de_nucleos}         ")
    print(f"| quantidade de núcleos logicos: {qntd_nucleos_log}")
    print(f"| uso da cpu: {uso_da_cpu}            ")
    print("| --------------------------------- |")

    pass


# 3. Obter informações da memória RAM

def obter_informacoes_ram():
    memoria = psutil.virtual_memory()
    # Memória total
    memoria_total = memoria.total
    # Memória 
    memoria_disponivel = memoria.available
    # Memória utilizada
    memoria_usada = memoria.used
    # Porcentagem de utilização
    memoria_utilizada = memoria.percent
    # Retornar informações coletadas
    print("|    informações da memoria:    |")
    print("| --------------------------------- |")
    print(f"| memoria total: {memoria_total}           ")
    print(f"| memoria disponivel: {memoria_disponivel} ")
    print(f"| memoria usada: {memoria_usada}           ")
    print(f"| memoria utilizada: {memoria_utilizada}   ")
    print("| --------------------------------- |")

    return memoria_utilizada
    return memoria_usada
    return memoria_disponivel
    return memoria_total

    pass


# 4. Reunir informações do hardware

def obter_informacoes_hardware():
    cpu = obter_informacoes_cpu()

    ram = obter_informacoes_ram()

    hardware = {
        "CPU": cpu,
        "RAM": ram
    }
    return hardware

    pass
