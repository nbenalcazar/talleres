import pytest
from Tramites import (
    validar_cedula,
    validar_fecha,
    clasificar_tiempo,
    calcular_promedio,
    resumen_diario,
)

# Una cédula válida de exactamente 10 dígitos debe retornar True
# Sugerencia de Copilot aceptada: nombre más descriptivo.
#def test_cedula_valida():
def test_validar_cedula_con_10_digitos_devuelve_true():
    assert validar_cedula("1234567890") == True

# Una cédula con menos de 10 dígitos debe retornar False
# Sugerencia de Copilot aceptada: nombre más descriptivo.
def test_validar_cedula_con_menos_de_10_digitos_devuelve_false():
    assert validar_cedula("123456789") == False

    # Una fecha válida debe retornar True
    # Sugerencia de Copilot aceptada: nombre más descriptivo.
def test_validar_fecha_con_fecha_valida_devuelve_true():
    assert validar_fecha("31/12/2023") == True

# Una fecha inexistente debe retornar False 
def test_fecha_invalida_retorna_false():
    assert validar_fecha("31/02/2023") == False
# Un tiempo de 10 minutos debe clasificarse como Ágil
# Sugerencia de Copilot aceptada:
# Se eliminó esta prueba porque el caso límite de 10 minutos
# ya está cubierto por la prueba parametrizada.
#def test_tiempo_10_minutos_retorna_agil():
  #  assert clasificar_tiempo(10) == "Ágil"
# Un tiempo de 20 minutos debe clasificarse como Normal
def test_tiempo_20_minutos_retorna_normal():
    assert clasificar_tiempo(20) == "Normal"
# Un tiempo de 31 minutos debe clasificarse como Demorada
def test_tiempo_31_minutos_retorna_demorada():
    assert clasificar_tiempo(31) == "Demorada"
# Un tiempo negativo debe generar ValueError
#def test_tiempo_negativo_lanza_valueerror():
    #try:
       # clasificar_tiempo(-10)
        #assert False, "Se esperaba ValueError"
    #except ValueError:
       # assert True
# Sugerencia de Copilot aceptada: se simplificó la prueba usando pytest.raises.
def test_tiempo_negativo_lanza_valueerror():
    with pytest.raises(ValueError):
        clasificar_tiempo(-10)
 # El promedio de varios tiempos debe calcularse correctamente
#def test_promedio_tiempos():
# Sugerencia de Copilot aceptada:
# Se mejoró el nombre para describir claramente el escenario probado.
def test_calcular_promedio_valores_enteros_devuelve_float_esperado():
    tiempos = [10, 20, 30]
    assert calcular_promedio(tiempos) == 20
# El promedio debe redondearse a dos decimales
def test_promedio_redondeado():
    tiempos = [10, 20, 30, 25]
    assert calcular_promedio(tiempos) == 21.25
    # Un registro válido debe procesarse correctamente
def test_resumen_diario_registro_valido():
    registros = [
        {"cedula": "1234567890", "fecha": "01/01/2023", "minutos": 10},
        {"cedula": "0987654321", "fecha": "02/01/2023", "minutos": 20},
    ]
    resumen = resumen_diario(registros)
    assert resumen["total"] == 2
    assert resumen["promedio"] == 15.0
    assert resumen["por_categoria"]["Ágil"] == 1
    assert resumen["por_categoria"]["Normal"] == 1
    assert resumen["por_categoria"]["Demorada"] == 0

# Probar cédulas válidas e inválidas con diferentes escenarios
@pytest.mark.parametrize("cedula, esperado", [
    ("1234567890", True),
    ("123456789", False),
    ("12345678901", False),
    ("0102A30405", False),
    ("", False),
])
def test_cedula_parametrizada(cedula, esperado):
    assert validar_cedula(cedula) == esperado


# Probar fechas válidas, inválidas y casos límite
@pytest.mark.parametrize("fecha, esperado", [
    ("15/08/2026", True),
    ("31/01/2026", True),
    ("31/02/2026", False),
    ("31/04/2026", False),
    ("15-08-2026", False),
    ("31/12/2100", True),
])
def test_fecha_parametrizada(fecha, esperado):
    assert validar_fecha(fecha) == esperado


# Probar los límites y categorías de los tiempos de atención
@pytest.mark.parametrize("tiempo, esperado", [
    (0, "Ágil"),
    (10, "Ágil"),
    (11, "Normal"),
    (20, "Normal"),
    (30, "Normal"),
    (31, "Demorada"),
    (60, "Demorada"),
])
def test_tiempo_parametrizado(tiempo, esperado):
    assert clasificar_tiempo(tiempo) == esperado