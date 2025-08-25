# Gerador Automático de Testes Unitários (Simulado Localmente), pois não tenho cartão de crédito para o azure infelizmente, e sei que localmente não é o
esperado pela DIO, mas infelizmente, não tive como faze-lo virtualmente, mas segue o script local: 

A geração de testes é simulada localmente, mas o fluxo é equivalente ao uso de modelos de linguagem (como LangChain + Azure ChatGPT).

Para funções diferentes de soma(a, b), o script retorna uma mensagem indicando que os testes ainda não foram implementados.

Este projeto simula a geração automática de **testes unitários** para funções Python.  
Ele foi adaptado para rodar localmente.

## Tecnologias Utilizadas

- Python 3.13+
- pytest
- Git/GitHub

## Objetivo

Demonstrar a capacidade de estruturar um projeto, criar scripts que geram testes unitários e documentar todo o processo, simulando a integração com modelos de linguagem.

## Estrutura do Projeto

- scripts/gerar_testes_local.py: Script que simula a geração de testes unitários.
- tests/test_soma.py: Exemplo de testes unitários gerados automaticamente.
- images Pasta para imagens de resultados.
- README.md: Documentação do projeto.

## Configuração do Ambiente

1. Criei um ambiente virtual Python:

```bash
python -m venv venv
venv\Scripts\activate  # Windows

## Exemplos de Testes Gerados

Testes com números positivos

Testes com números negativos

Testes com zero

Testes mistos (positivo + negativo)

