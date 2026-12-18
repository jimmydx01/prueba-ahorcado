"""
dibujos.py
Etapas del dibujo del ahorcado.

Estructura de datos usada:
    Tupla -> las 7 etapas no cambian durante el programa, por eso se
             guardan en una tupla (estructura inmutable).
"""

ETAPAS = (
    """
       +---+
       |   |
           |
           |
           |
    =========""",
    """
       +---+
       |   |
       O   |
           |
           |
    =========""",
    """
       +---+
       |   |
       O   |
       |   |
           |
    =========""",
    """
       +---+
       |   |
       O   |
      /|   |
           |
    =========""",
    """
       +---+
       |   |
       O   |
      /|\\  |
           |
    =========""",
    """
       +---+
       |   |
       O   |
      /|\\  |
      /    |
    =========""",
    """
       +---+
       |   |
       O   |
      /|\\  |
      / \\  |
    =========""",
)


def obtener_dibujo(errores, max_errores):
    """
    Devuelve la etapa del dibujo segun el avance de errores.
    Como cada nivel permite una cantidad distinta de errores,
    se calcula la proporcion para que el dibujo siempre se
    complete justo en el ultimo error.
    """
    ultima_etapa = len(ETAPAS) - 1
    indice = round(errores * ultima_etapa / max_errores)
    return ETAPAS[indice]
