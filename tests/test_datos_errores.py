"""Casos de error y bordes de las funciones de datos y gráficos."""

import polars as pl
import pytest

from src.datos import generar_ventas, resumen_por_producto, resumen_por_region
from src.graficos import barras_region


def test_generar_ventas_con_n_negativo_lanza_excepcion():
    # Preparar / Ejecutar / Verificar
    with pytest.raises(ValueError):
        generar_ventas(n=-1)


def test_resumen_por_region_sin_columna_ventas_lanza_excepcion():
    # Preparar
    tabla = pl.DataFrame({"region": ["Norte"], "clientes": [10]})

    # Ejecutar / Verificar
    with pytest.raises(pl.exceptions.ColumnNotFoundError):
        resumen_por_region(tabla)


def test_resumen_por_producto_con_dataframe_vacio_devuelve_vacio(ventas_vacias):
    # Preparar / Ejecutar
    resumen = resumen_por_producto(ventas_vacias)

    # Verificar
    assert resumen.height == 0
    assert set(resumen.columns) == {"producto", "ventas_total", "ventas_promedio"}


def test_barras_region_con_dataframe_vacio_devuelve_figura(ventas_vacias):
    # Preparar / Ejecutar
    figura = barras_region(ventas_vacias)

    # Verificar
    import matplotlib.figure

    assert isinstance(figura, matplotlib.figure.Figure)
    assert len(figura.axes) > 0
