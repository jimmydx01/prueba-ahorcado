# Juego del Ahorcado

**Asignatura:** Lógica de Programación 1-CIB-1B
**Integrante:** Enrique Ismael Casanova Morales
**Docente:** Heredia Jiménez Estefanía Vanessa
**Fecha:** 10 de diciembre de 2026

## Objetivo del sistema

Desarrollar en Python un juego del ahorcado para consola que aplique los contenidos de la asignatura: funciones, estructuras condicionales, estructuras repetitivas y estructuras de datos (listas, tuplas, diccionarios y conjuntos), con niveles de dificultad y escenarios de prueba que comprueben su funcionamiento.

## Descripción de funcionalidades

- **Menú principal:** jugar, ver instrucciones, ver marcador e historial, y salir.
- **Categorías:** animales, frutas, países y tecnología. Las palabras se guardan en un diccionario cuyas claves son las categorías y cuyos valores son listas de tuplas `(palabra, pista)`.
- **Niveles de dificultad:** se guardan en un diccionario de tuplas `(nombre, errores permitidos, errores para mostrar la pista)`.

  | Nivel | Errores permitidos | Pista |
  |---|---|---|
  | Fácil | 8 | Desde el inicio |
  | Normal | 6 | Después de 3 errores |
  | Difícil | 4 | Sin pista |

- **Partida:** su estado se guarda en un diccionario. Las letras adivinadas y falladas se guardan en conjuntos, y el dibujo avanza con cada error.
- **Validación de la letra:** `validar_letra()` revisa que la entrada sea una sola letra, que no tenga tilde y que no esté repetida. Retorna una tupla `(es_valida, mensaje)`.
- **Marcador e historial:** el marcador es un diccionario de victorias y derrotas. El historial es una lista de tuplas `(palabra, categoría, nivel, resultado, errores)`.
- **Escenarios de prueba:** `escenarios.py` comprueba automáticamente 5 escenarios de partida y 6 de validación de letras.

## Estructura del repositorio

```
juego-ahorcado/
├── diagramas/
│   ├── 01_arquitectura      # Módulos, funciones y estructuras de datos
│   ├── 02_flujo_general     # Menú principal (main.py)
│   ├── 03_flujo_partida     # Desarrollo de una partida (juego.py)
│   └── 04_escenarios        # Niveles y escenarios de una jugada
│       (cada diagrama en .drawio, .png y .jpg)
├── src/
│   ├── main.py        # Menú, marcador e historial
│   ├── juego.py       # Lógica de la partida
│   ├── palabras.py    # Banco de palabras por categoría
│   ├── niveles.py     # Niveles de dificultad
│   ├── dibujos.py     # Etapas del dibujo
│   └── escenarios.py  # Pruebas automáticas de escenarios
└── README.md
```

## Requisitos y ejecución

Se necesita Python 3.10 o superior. No usa librerías externas.

```
cd src
python main.py        # para jugar
python escenarios.py  # para ejecutar los escenarios de prueba
```

## Herramientas

Python, Visual Studio Code, Git, GitHub y draw.io.
