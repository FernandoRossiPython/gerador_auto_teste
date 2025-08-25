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

if __name__ == "__main__":
    pytest.main()