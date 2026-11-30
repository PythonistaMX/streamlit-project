"""Pruebas de la interfaz con streamlit.testing.v1.AppTest."""

from pathlib import Path

from streamlit.testing.v1 import AppTest

from src.datos import REGIONES

RAIZ = Path(__file__).resolve().parents[1]


def test_inicio_al_cargar_muestra_metricas_globales():
    # Preparar
    app = AppTest.from_file(str(RAIZ / "app.py"))

    # Ejecutar
    app.run()

    # Verificar
    assert not app.exception
    assert "Dashboard de Ventas" in app.title[0].value
    etiquetas = [m.label for m in app.metric]
    assert "Total ventas" in etiquetas
    assert "Promedio diario" in etiquetas
    assert "Total clientes" in etiquetas
    assert "Días registrados" in etiquetas


def test_dashboard_sin_regiones_muestra_advertencia():
    # Preparar
    app = AppTest.from_file(str(RAIZ / "pages/1_dashboard.py"))
    app.run()
    assert not app.exception

    # Ejecutar
    app.sidebar.multiselect[0].set_value([])
    app.run()

    # Verificar
    assert not app.exception
    assert any("No hay datos para los filtros seleccionados." in w.value for w in app.warning)


def test_dashboard_con_una_region_actualiza_las_metricas():
    # Preparar
    app = AppTest.from_file(str(RAIZ / "pages/1_dashboard.py"))
    app.run()
    assert not app.exception
    region = REGIONES[0]

    # Ejecutar
    app.sidebar.multiselect[0].set_value([region])
    app.run()

    # Verificar
    assert not app.exception
    assert not app.warning
    etiquetas = [m.label for m in app.metric]
    assert "Total ventas" in etiquetas
    assert "Registros" in etiquetas


def test_exploracion_con_region_seleccionada_no_falla():
    # Preparar
    app = AppTest.from_file(str(RAIZ / "pages/2_exploracion.py"))
    app.run()
    assert not app.exception

    # Ejecutar
    app.sidebar.selectbox[0].set_value(REGIONES[0])
    app.run()

    # Verificar
    assert not app.exception
    assert "Exploración de datos" in app.title[0].value


def test_datos_con_n_filas_limita_la_tabla():
    # Preparar
    app = AppTest.from_file(str(RAIZ / "pages/3_datos.py"))
    app.run()
    assert not app.exception

    # Ejecutar
    app.sidebar.number_input[0].set_value(10)
    app.run()

    # Verificar
    assert not app.exception
    assert any("Mostrando 10 de" in s.value for s in app.subheader)
