"""
palabras.py
Banco de palabras del juego.

Estructura de datos usada:
    Diccionario -> la clave es el nombre de la categoria.
    Lista       -> cada categoria guarda una lista de palabras.
    Tupla       -> cada palabra va junto a su pista: (palabra, pista).
                   Se usa tupla porque la pareja no debe modificarse.
"""

import random

CATEGORIAS = {
    "ANIMALES": [
        ("PERRO", "Es conocido como el mejor amigo del ser humano."),
        ("TORTUGA", "Lleva su casa en la espalda."),
        ("CONDOR", "Ave nacional del Ecuador."),
        ("JIRAFA", "Es el animal mas alto del mundo."),
        ("DELFIN", "Mamifero marino muy inteligente."),
    ],
    "FRUTAS": [
        ("MARACUYA", "Fruta acida con muchas semillas, ideal para jugos."),
        ("GUAYABA", "Se usa para hacer dulce y mermelada."),
        ("NARANJILLA", "Fruta tipica de la Sierra, se toma en jugo."),
        ("PAPAYA", "Fruta tropical de pulpa anaranjada."),
        ("MANZANA", "Fruta roja o verde que se asocia con Newton."),
    ],
    "PAISES": [
        ("ECUADOR", "Pais atravesado por la linea equinoccial."),
        ("COLOMBIA", "Pais vecino del norte del Ecuador."),
        ("PERU", "Pais vecino del sur, famoso por Machu Picchu."),
        ("MEXICO", "Pais de los tacos y los mariachis."),
        ("CHILE", "Pais largo y angosto de Sudamerica."),
    ],
    "TECNOLOGIA": [
        ("PYTHON", "Lenguaje de programacion usado en este proyecto."),
        ("TECLADO", "Dispositivo para escribir en la computadora."),
        ("INTERNET", "Red mundial que conecta computadoras."),
        ("SERVIDOR", "Equipo que ofrece servicios a otros equipos."),
        ("PROGRAMA", "Conjunto de instrucciones que ejecuta la computadora."),
    ],
}


def obtener_categorias():
    """Devuelve una lista con los nombres de las categorias."""
    return list(CATEGORIAS.keys())


def elegir_palabra(categoria):
    """
    Elige al azar una tupla (palabra, pista) de la categoria indicada.
    Retorna la tupla completa.
    """
    return random.choice(CATEGORIAS[categoria])
