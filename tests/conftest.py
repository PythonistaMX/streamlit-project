"""Fixtures compartidas de los datos de ejemplo del dashboard."""

import polars as pl
import pytest

from src.datos import generar_ventas


@pytest.fixture
def ventas_muestra():
    """DataFrame de 50 filas sintéticas, reproducible."""
    return generar_ventas(seed=42, n=50)


@pytest.fixture
def ventas_vacias():
    """DataFrame de ventas sin filas, con el esquema habitual.

    ``generar_ventas(n=0)`` no sirve aquí: la columna fecha queda nula
    y Polars no puede convertirla a fecha.
    """
    return pl.DataFrame(
        schema={
            "fecha": pl.Date,
            "region": pl.String,
            "producto": pl.String,
            "ventas": pl.Int64,
            "clientes": pl.Int64,
        }
    )
