"""
escenarios.py
Pruebas automaticas de los escenarios del juego.
Ejecutar con:  python escenarios.py

Cada escenario es una tupla:
    (descripcion, palabra, nivel, letras_jugadas, resultado_esperado)

Las letras se juegan sin escribirlas por teclado, usando las mismas
funciones del juego (crear_partida, procesar_letra, verificar_estado).
"""

from juego import crear_partida, procesar_letra, verificar_estado, validar_letra
from niveles import NIVELES

ESCENARIOS_PARTIDA = [
    ("Gana sin errores", "PERU", NIVELES["2"], ["P", "E", "R", "U"], "victoria"),
    ("Gana con algunos errores", "CHILE", NIVELES["2"], ["A", "C", "H", "O", "I", "L", "E"], "victoria"),
    ("Pierde en nivel normal (6 errores)", "PERU", NIVELES["2"], ["A", "B", "C", "D", "F", "G"], "derrota"),
    ("Pierde en nivel dificil (4 errores)", "PERU", NIVELES["3"], ["A", "B", "C", "D"], "derrota"),
    ("Sigue en juego en nivel facil", "PERU", NIVELES["1"], ["A", "B", "C", "D", "F", "G"], "en_juego"),
]

# Cada escenario de validacion es (entrada, letras_usadas, es_valida_esperado)
ESCENARIOS_VALIDACION = [
    ("A", set(), True),
    ("AB", set(), False),
    ("5", set(), False),
    ("Á", set(), False),
    ("Ñ", set(), True),
    ("A", {"A"}, False),
]


def jugar_escenario(palabra, nivel, letras):
    """Juega las letras indicadas y devuelve el estado final de la partida."""
    estado = crear_partida(palabra, "pista de prueba", nivel)
    for letra in letras:
        if verificar_estado(estado) != "en_juego":
            break
        procesar_letra(estado, letra)
    return verificar_estado(estado)


def ejecutar_escenarios():
    """Ejecuta todos los escenarios y muestra cuantos pasaron."""
    aprobados = 0
    total = len(ESCENARIOS_PARTIDA) + len(ESCENARIOS_VALIDACION)

    print("\n  ESCENARIOS DE PARTIDA")
    for descripcion, palabra, nivel, letras, esperado in ESCENARIOS_PARTIDA:
        obtenido = jugar_escenario(palabra, nivel, letras)
        if obtenido == esperado:
            aprobados += 1
            marca = "OK   "
        else:
            marca = "FALLO"
        print(f"  [{marca}] {descripcion}: esperado={esperado}, obtenido={obtenido}")

    print("\n  ESCENARIOS DE VALIDACION DE LETRAS")
    for entrada, usadas, esperado in ESCENARIOS_VALIDACION:
        es_valida, mensaje = validar_letra(entrada, usadas)
        if es_valida == esperado:
            aprobados += 1
            marca = "OK   "
        else:
            marca = "FALLO"
        detalle = mensaje if mensaje else "letra aceptada"
        print(f"  [{marca}] Entrada '{entrada}': {detalle}")

    print(f"\n  Resultado: {aprobados} de {total} escenarios correctos.")


if __name__ == "__main__":
    ejecutar_escenarios()
