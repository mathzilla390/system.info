
# ==================================
# NETWORK INFO
# ==================================

# 1. Importar bibliotecas
import psutil
import socket


# 2. Obter hostname e IP

def obter_identificacao_rede():

    # Nome do computador
    nome_do_computador_na_rede = socket.gethostname()

    # Endereço IP
    endereco_ip = socket.gethostbyname(nome_do_computador_na_rede)

    # Organizar informações
    identificacao = {
        "Hostname": nome_do_computador_na_rede,
        "IP": endereco_ip
    }

    # Retornar informações
    return identificacao


# 3. Obter interfaces de rede

def obter_interfaces_rede():

    # Identificar interfaces disponíveis
    interfaces_rede = psutil.net_if_addrs()

    # Identificar endereços MAC
    interfaces = {}

    for nome, enderecos in interfaces_rede.items():

        macs = []

        for endereco in enderecos:

            if endereco.family == psutil.AF_LINK:
                macs.append(endereco.address)

        interfaces[nome] = macs

    # Retornar informações
    return interfaces


# 4. Reunir informações da rede

def obter_informacoes_rede():

    # Chamar função de identificação
    identificacao = obter_identificacao_rede()

    # Chamar função de interfaces
    interfaces = obter_interfaces_rede()

    # Reunir resultados
    rede = {
        "Identificacao": identificacao,
        "Interfaces": interfaces
    }

    # Retornar informações
    return rede
