import pytest

from pagos.descuentos import calcular_descuento


@pytest.mark.parametrize("monto, descuento", [
    (60_000, 6_000),
    (100_000, 10_000),
    (150_001, 15_000),
])
def test_cliente_frecuente_recibe_diez_por_ciento(monto, descuento):
    assert calcular_descuento(monto, frecuente=True) == descuento


@pytest.mark.parametrize("monto", [200_000, 250_000, 1_000_000])
def test_descuento_frecuente_no_supera_tope_de_20000(monto):
    assert calcular_descuento(monto, frecuente=True) == 20_000


@pytest.mark.parametrize("monto", [1, 30_000, 100_000])
def test_cliente_no_frecuente_no_recibe_descuento(monto):
    assert calcular_descuento(monto, frecuente=False) == 0


@pytest.mark.parametrize("monto", [0, -1, -50_000])
def test_monto_menor_o_igual_a_cero_es_error(monto):
    with pytest.raises(ValueError):
        calcular_descuento(monto, frecuente=True)


@pytest.mark.parametrize("monto", [True, 10.5, "100"])
def test_monto_que_no_es_entero_es_error(monto):
    with pytest.raises(ValueError):
        calcular_descuento(monto, frecuente=True)
