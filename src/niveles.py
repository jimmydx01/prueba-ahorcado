"""
niveles.py
Niveles de dificultad (escenarios de juego).

Estructura de datos usada:
    Diccionario -> la clave es la opcion del menu ("1", "2", "3").
    Tupla       -> cada nivel es (nombre, errores_permitidos, errores_para_pista).
                   errores_para_pista indica despues de cuantos errores
                   se muestra la pista. None significa que nunca se muestra.
"""

NIVELES = {
    "1": ("FACIL", 8, 0),       # 8 errores y pista desde el inicio
    "2": ("NORMAL", 6, 3),      # 6 errores y pista despues de 3 errores
    "3": ("DIFICIL", 4, None),  # 4 errores y sin pista
}


def describir_nivel(opcion):
    """Devuelve un texto corto que explica el nivel elegido."""
    nombre, max_errores, errores_pista = NIVELES[opcion]
    if errores_pista is None:
        detalle_pista = "sin pista"
    elif errores_pista == 0:
        detalle_pista = "pista desde el inicio"
    else:
        detalle_pista = f"pista despues de {errores_pista} errores"
    return f"{nombre}: {max_errores} errores permitidos, {detalle_pista}"
