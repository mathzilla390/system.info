
# O que você precisa fazer
# 1. Identificar qual sistema operacional está sendo utilizado.
# 2. Identificar a versão do sistema.
# 3. Identificar a arquitetura do computador (32 ou 64 bits).
# 4. Identificar o nome da máquina.
# 5. Exibir todas essas informações organizadamente no terminal.

# Importar os módulos necessários
import platform
import socket


def obter_informacoes_sistema():
    # Obter o nome do sistema operacional e guardar em uma variável
    nome_do_sistema = platform.system()
    # Obter a versão do sistema
    versao_do_sistema = platform.release()
    # Obter a arquitetura (32 ou 64 bits)
    arquitetura = platform.architecture()

    informacoes_da_versao = platform.version()
    # Obter o nome da máquina
    nome_do_computador_na_rede = socket.gethostname()

    # Exibir tudo de forma organizada

    print("|     informações do sistema:    |")
    print("| --------------------------------- |")
    print(f"| nome: {nome_do_sistema}                        ")
    print(f"| versão: {versao_do_sistema}                    ")
    print(f"| informações: {informacoes_da_versao}           ")
    print(f"| arquitetura do sistema: {arquitetura}          ")
    print("| --------------------------------- |")

pass