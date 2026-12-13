# System Info — Inventário de Computador

## Sobre o projeto

O **System Info** é um projeto desenvolvido em Python com o objetivo de coletar e apresentar informações sobre um computador.

A ferramenta reúne informações do sistema operacional, hardware e rede, organizando os dados em uma apresentação no terminal.

## Funcionalidades

- **Sistema operacional:** identificação do sistema, versão, arquitetura e hostname.
- **Hardware:** identificação do processador, quantidade de núcleos, uso da CPU e memória RAM.
- **Rede:** hostname, endereço IP, interfaces de rede e endereços MAC.
- **Apresentação:** organização das informações coletadas no terminal.

## Tecnologias utilizadas

- Python
- Platform
- Psutil
- Socket

## Estrutura do projeto

```text
system-info/
│
├── main.py
│
├── modules/
│   ├── __init__.py
│   ├── system.py
│   ├── hardware.py
│   └── network.py
│
├── reports/
│
└── README.md
```

## Instalação

Clone o repositório:

```bash
git clone URL_DO_SEU_REPOSITORIO
```

Entre na pasta:

```bash
cd system-info
```

Instale a dependência:

```bash
pip install psutil
```

## Como executar

Na pasta principal do projeto, execute:

```bash
python main.py
```

## Objetivo de aprendizado

Este projeto foi desenvolvido como parte dos meus estudos em Python, com foco em:

- Fundamentos da linguagem.
- Utilização de bibliotecas.
- Criação e organização de módulos.
- Funções e estruturas de dados.
- Coleta e manipulação de informações do sistema.
- Integração entre diferentes arquivos Python.

## Status

**Versão 1.0 — Estrutura inicial desenvolvida.**

Projeto educacional em evolução.
