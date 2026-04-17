import pytest
from boletim.calculos import calcular_media

def test_lista_vazia():
    with pytest.raises(ValueError, match="A lista de notas não pode estar vazia"):
        calcular_media()


def test_string_como_lista():
    with pytest.raises(TypeError, match="As notas devem ser uma lista numérica"):
        calcular_media("OITO")

def test_list_nao_numerica():
    with pytest.raises(TypeError, match="As notas devem ser uma lista numérica"):
        calcular_media(["um", "oito"])

def test_notas_maiores_10():
    with pytest.raises(ValueError):
        calcular_media([11, 100])

def test_notas_menor_0():
    with pytest.raises(ValueError):
        calcular_media([11, 100])

def test_numeros_inves_lista():
    with pytest.raises(ValueError):
        calcular_media(8)