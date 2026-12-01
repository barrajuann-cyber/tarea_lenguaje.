#Silver Alexander Diaz Barranco
#Este programa implementa un juego de preguntas n excepciones.
#30 de noviembre de 2026

def cargar_preguntas(ruta_archivo):
    """1. Lee un archivo de texto con preguntas y respuestas y retorna una lista de tuplas."""
    preguntas = []
    with open(ruta_archivo, "r", encoding="utf-8") as archivo:
        for num_linea, linea in enumerate(archivo, start=1):
            contenido = linea.strip()
            if not contenido:
                continue
            if "|" not in contenido:
                print(f"Advertencia: línea {num_linea} omitida por formato inválido.")
                continue
            partes = contenido.split("|", 1)
            pregunta = partes[0].strip()
            respuesta = partes[1].strip().lower()
            if not pregunta or not respuesta:
                print(f"Advertencia: línea {num_linea} omitida por datos incompletos.")
                continue
            preguntas.append((pregunta, respuesta))
    print(f"Se cargaron {len(preguntas)} preguntas correctamente.")
    return preguntas


def mostrar_pregunta(pregunta):
    """2. Muestra una pregunta en pantalla."""
    print("\n" + "-" * 40)
    print(pregunta)


def pedir_respuesta():
    """3. Pide la respuesta al usuario y la retorna limpia y en minúsculas."""
    return input("Tu respuesta: ").strip().lower()


def verificar_respuesta(respuesta_usuario, respuesta_correcta):
    """4. Compara la respuesta del usuario con la correcta y retorna True/False."""
    return respuesta_usuario == respuesta_correcta


def jugar_ronda(preguntas, puntaje_actual):
    """5. Recorre las preguntas, llama a las funciones anteriores y lleva el puntaje."""
    if not preguntas:
        print("No hay preguntas disponibles para jugar.")
        return puntaje_actual

    for pregunta, respuesta_correcta in preguntas:
        mostrar_pregunta(pregunta)
        respuesta_usuario = pedir_respuesta()
        if verificar_respuesta(respuesta_usuario, respuesta_correcta):
            puntaje_actual += 10
            print("Correcto, Sumas 10 puntos.")
        else:
            print(f"Incorrecto. La respuesta correcta era: {respuesta_correcta}")

    print(f"\nPuntaje total acumulado: {puntaje_actual}")
    return puntaje_actual


def mostrar_menu():
    """6. Muestra el menu principal y retorna la opcion elegida por el usuario."""
    print("\n--- QUIZ GAME ---")
    print("1. Jugar")
    print("2. Ver puntaje actual")
    print("3. Salir")
    opcion = int(input("Elige una opción: ").strip())
    if opcion not in (1, 2, 3):
        raise ValueError("Opción fuera de rango.")
    return opcion


def main():
    """7. Funcion principal que controla el flujo del programa."""
    ruta = "literatura.txt"
    puntaje = 0

    try:
        preguntas = cargar_preguntas(ruta)
        while True:
            try:
                opcion = mostrar_menu()
                if opcion == 1:
                    puntaje = jugar_ronda(preguntas, puntaje)
                elif opcion == 2:
                    print(f"\nPuntaje actual: {puntaje}")
                elif opcion == 3:
                    print("Gracias por jugar, Hasta pronto.")
                    break
            except ValueError:
                print("Error: ingresa un numero valido entre 1 y 3.")
    except FileNotFoundError:
        print(f"Error: no se encontro el archivo '{ruta}'. Verifica que exista.")
    except Exception as error:
        print(f"Ocurrio un error inesperado: {error}")


if __name__ == "__main__":
    main()