"""
Script para simular a geração de testes unitários localmente
"""

import os

# Função que será testada
def soma(a, b):
    return a + b

# Função que simula a geração de testes
def gerar_testes_mock(codigo_fonte: str):
    if "def soma" in codigo_fonte:
        return """
import pytest
from scripts.gerar_testes_local import soma

def test_soma_positivos():
    assert soma(2, 3) == 5
    assert soma(10, 15) == 25

def test_soma_negativos():
    assert soma(-1, -1) == -2
    assert soma(-5, -10) == -15

def test_soma_zero():
    assert soma(0, 0) == 0
    assert soma(0, 5) == 5
    assert soma(7, 0) == 7

def test_soma_mistos():
    assert soma(-5, 5) == 0
    assert soma(-3, 10) == 7
"""
    else:
        return "# Testes ainda não implementados para esta função"

# Exemplo de uso
if __name__ == "__main__":
    codigo = """
def soma(a, b):
    return a + b
"""
    testes = gerar_testes_mock(codigo)
    print("=== Testes Gerados ===")
    print(testes)

    # Salvar em arquivo
    os.makedirs("tests", exist_ok=True)
    with open("tests/test_soma.py", "w") as f:
        f.write(testes)