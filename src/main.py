"""
main.py
Punto de entrada del Juego del Ahorcado.
Muestra el menu, lleva el marcador y el historial de partidas.
Ejecutar con:  python main.py
"""

from palabras import obtener_categorias, elegir_palabra
from niveles import NIVELES, describir_nivel
from juego import jugar_partida


def mostrar_menu():
    """Imprime las opciones del menu principal."""
    print("\n" + "=" * 42)
    print("          JUEGO DEL AHORCADO")
    print("=" * 42)
    print("  1. Jugar")
    print("  2. Ver instrucciones")
    print("  3. Ver marcador e historial")
    print("  4. Salir")


def mostrar_instrucciones():
    """Explica las reglas del juego y los niveles."""
    print("\n  INSTRUCCIONES")
    print("  - Elige una categoria y un nivel de dificultad.")
    print("  - Adivina la palabra secreta escribiendo una letra a la vez.")
    print("  - Cada letra incorrecta agrega una parte al dibujo.")
    print("  - Niveles:")
    for opcion in NIVELES:
        print(f"      {opcion}. {describir_nivel(opcion)}")


def elegir_opcion(titulo, opciones):
    """
    Muestra una lista numerada y devuelve la posicion elegida (0, 1, 2...).
    Se usa tanto para categorias como para niveles.
    """
    print(f"\n  {titulo}:")
    for numero, texto in enumerate(opciones, start=1):
        print(f"  {numero}. {texto}")

    while True:
        opcion = input("  Elige una opcion: ").strip()
        if opcion.isdigit() and 1 <= int(opcion) <= len(opciones):
            return int(opcion) - 1
        print("  -> Opcion no valida.")


def mostrar_marcador(marcador, historial):
    """Muestra el diccionario del marcador y la lista de partidas."""
    print(f"\n  Victorias: {marcador['victorias']} | Derrotas: {marcador['derrotas']}")
    if not historial:
        print("  Aun no hay partidas jugadas.")
        return
    print("\n  Historial de partidas:")
    # Cada elemento del historial es una tupla
    for numero, partida in enumerate(historial, start=1):
        palabra, categoria, nivel, resultado, errores = partida
        print(f"  {numero}. {palabra} ({categoria}, {nivel}) -> {resultado}, {errores} errores")


def nueva_partida(marcador, historial):
    """Prepara y juega una partida, y guarda su resultado."""
    categorias = obtener_categorias()
    categoria = categorias[elegir_opcion("Categorias", categorias)]

    # Lista con la descripcion de cada nivel, armada con un bucle FOR
    textos_niveles = []
    for opcion in NIVELES:
        textos_niveles.append(describir_nivel(opcion))
    posicion = elegir_opcion("Niveles", textos_niveles)
    nivel = list(NIVELES.values())[posicion]   # tupla del nivel elegido

    palabra, pista = elegir_palabra(categoria)
    resultado, errores = jugar_partida(palabra, pista, nivel)

    # Actualizar el diccionario del marcador
    if resultado == "victoria":
        marcador["victorias"] += 1
    else:
        marcador["derrotas"] += 1

    # Guardar la partida como tupla dentro de la lista historial
    historial.append((palabra, categoria, nivel[0], resultado, errores))


def main():
    """Controla el flujo general del programa."""
    marcador = {"victorias": 0, "derrotas": 0}   # diccionario
    historial = []                                # lista de tuplas

    # Bucle principal: se repite hasta que el usuario elige salir
    while True:
        mostrar_menu()
        opcion = input("  Selecciona una opcion: ").strip()

        if opcion == "1":
            nueva_partida(marcador, historial)
        elif opcion == "2":
            mostrar_instrucciones()
        elif opcion == "3":
            mostrar_marcador(marcador, historial)
        elif opcion == "4":
            print("\n  Gracias por jugar. Hasta pronto!")
            break
        else:
            print("  -> Opcion no valida, intenta de nuevo.")


# Solo se ejecuta si el archivo se corre directamente
if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\n\n  Juego finalizado por el usuario.")
