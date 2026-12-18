"""
juego.py
Logica de una partida del ahorcado.

Estructuras de datos usadas:
    Diccionario -> "estado" guarda toda la informacion de la partida.
    Conjunto    -> letras adivinadas y falladas (no permite repetidas).
    Tupla       -> validar_letra y jugar_partida retornan dos valores juntos.
"""

from dibujos import obtener_dibujo

# Letras aceptadas. Incluye la Ñ y excluye vocales con tilde,
# porque las palabras del juego se escriben sin tildes.
LETRAS_VALIDAS = "ABCDEFGHIJKLMNÑOPQRSTUVWXYZ"


def crear_partida(palabra, pista, nivel):
    """
    Crea el diccionario con el estado inicial de una partida.
    nivel es la tupla (nombre, max_errores, errores_para_pista).
    """
    nombre_nivel, max_errores, errores_pista = nivel
    estado = {
        "palabra": palabra,
        "pista": pista,
        "nivel": nombre_nivel,
        "max_errores": max_errores,
        "errores_pista": errores_pista,
        "errores": 0,
        "adivinadas": set(),
        "falladas": set(),
    }
    return estado


def ocultar_palabra(estado):
    """Muestra las letras adivinadas y un guion bajo en las demas."""
    resultado = []
    # Bucle FOR: recorre cada letra de la palabra secreta
    for letra in estado["palabra"]:
        if letra in estado["adivinadas"]:
            resultado.append(letra)
        else:
            resultado.append("_")
    return " ".join(resultado)


def pista_disponible(estado):
    """Indica si ya se puede mostrar la pista segun el nivel."""
    if estado["errores_pista"] is None:
        return False
    return estado["errores"] >= estado["errores_pista"]


def mostrar_tablero(estado):
    """Imprime el dibujo, la palabra oculta, las letras falladas y la pista."""
    print(obtener_dibujo(estado["errores"], estado["max_errores"]))
    print(f"\n  Palabra: {ocultar_palabra(estado)}")

    if estado["falladas"]:
        falladas = ", ".join(sorted(estado["falladas"]))
    else:
        falladas = "ninguna"
    print(f"  Letras falladas: {falladas}")

    restantes = estado["max_errores"] - estado["errores"]
    print(f"  Intentos restantes: {restantes}")

    if pista_disponible(estado):
        print(f"  Pista: {estado['pista']}")
    print()


def validar_letra(entrada, letras_usadas):
    """
    Revisa si la entrada es una letra valida.
    Retorna una tupla (es_valida, mensaje).
    """
    if len(entrada) != 1:
        return (False, "Debes escribir una sola letra.")
    elif entrada not in LETRAS_VALIDAS:
        return (False, "Solo se permiten letras sin tilde (A-Z o Ñ).")
    elif entrada in letras_usadas:
        return (False, "Ya usaste esa letra, prueba otra.")
    else:
        return (True, "")


def pedir_letra(estado):
    """Pide una letra hasta que el jugador escriba una valida."""
    # Union de conjuntos: todas las letras ya usadas (aciertos y fallos)
    letras_usadas = estado["adivinadas"] | estado["falladas"]

    # Bucle WHILE: se repite hasta recibir una letra valida
    while True:
        entrada = input("  Ingresa una letra: ").strip().upper()
        es_valida, mensaje = validar_letra(entrada, letras_usadas)
        if es_valida:
            return entrada
        print(f"  -> {mensaje}")


def procesar_letra(estado, letra):
    """
    Actualiza el estado con la letra jugada.
    Retorna "acierto" o "error".
    """
    if letra in estado["palabra"]:
        estado["adivinadas"].add(letra)
        return "acierto"
    else:
        estado["falladas"].add(letra)
        estado["errores"] += 1
        return "error"


def palabra_completa(estado):
    """Retorna True si todas las letras de la palabra ya fueron adivinadas."""
    for letra in estado["palabra"]:
        if letra not in estado["adivinadas"]:
            return False
    return True


def verificar_estado(estado):
    """
    Revisa como va la partida.
    Retorna "victoria", "derrota" o "en_juego".
    """
    if palabra_completa(estado):
        return "victoria"
    elif estado["errores"] >= estado["max_errores"]:
        return "derrota"
    else:
        return "en_juego"


def jugar_partida(palabra, pista, nivel):
    """
    Ejecuta una partida completa con el jugador.
    Retorna una tupla (resultado, errores).
    """
    estado = crear_partida(palabra, pista, nivel)
    print(f"\n  Nivel {estado['nivel']}  |  La palabra tiene {len(palabra)} letras")

    # Bucle principal de la partida
    while verificar_estado(estado) == "en_juego":
        mostrar_tablero(estado)
        letra = pedir_letra(estado)
        if procesar_letra(estado, letra) == "acierto":
            print(f"  Bien! La letra '{letra}' esta en la palabra.")
        else:
            print(f"  La letra '{letra}' no esta en la palabra.")

    resultado = verificar_estado(estado)
    mostrar_tablero(estado)
    if resultado == "victoria":
        print(f"  *** GANASTE! La palabra era: {palabra} ***")
    else:
        print(f"  --- PERDISTE. La palabra era: {palabra} ---")
    return (resultado, estado["errores"])
