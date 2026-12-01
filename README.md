# tarea_lenguaje.
descripción de lo que aprendí y tarea atrasada

Introducción:
   El presente reporte muestra el desarrollo y funcionamiento de un juego de preguntas y respuestas sobre literatura ejecutado en consola, titulado Quiz Game de literatura. 
   
El programa fue desarrollado en el lenguaje Python utilizando Visual Studio Code y apoyado en un archivo externo de texto (literatura.txt) como fuente de datos. 

A lo largo del proyecto se implementaron funciones modulares, listas de tuplas, ciclos repetitivos y manejo de excepciones para garantizar la validación correcta de la información y una interacción fluida con el usuario.


Desarrollo:
   El programa está estructurado en siete funciones principales. Primero, cargar preguntas() abre el archivo literatura.txt, verifica que cada línea tenga el separador | y almacena cada par de pregunta y respuesta en una lista de tuplas, informando cuántas preguntas se cargaron correctamente. 
   
Durante la partida, jugar ronda() recorre dicha lista y se apoya en mostrar pregunta(), pedir respuesta() —que limpia espacios y convierte el texto a minúsculas— y verificar respuesta(), sumando 10 puntos por cada acierto o mostrando la respuesta correcta en caso de error. 

Finalmente, mostrar menú() y main() controlan la navegación entre jugar, consultar el puntaje acumulado o salir, protegiendo la ejecución mediante bloques try/except para atender errores de archivo no encontrado (File Not Found Error), entradas no numéricas o fuera de rango (ValueError) y excepciones generales (Exception).



Conclusiones:
   Con la realización de esta práctica aprendí a dividir un programa en funciones específicas para mantener el código ordenado, así como a leer archivos de texto externos y controlar errores comunes mediante excepciones. 
   
Lo que representó mayor reto fue validar el formato del archivo de preguntas y normalizar las respuestas del usuario con .strip().lower() para evitar fallos por mayúsculas o espacios extra, lo cual resolví aplicando condicionales y pruebas directas en la consola hasta lograr que todas las opciones del menú funcionan sin interrupciones.

Referencias:
El tutorial de Python: Entrada y salida (lectura y escritura de archivos). Documentación oficial de Python https://docs.python.org/es/3/tutorial/inputoutput.html
El tutorial de Python: Errores y excepciones. Documentación oficial de Python 3. https://docs.python.org/es/3/tutorial/errors.html
Apuntes y material de clase de la Unidad 1 de Programación.














Mostrar que si marca error



<img width="1469" height="220" alt="Captura de pantalla 2026-11-30 182637" src="https://github.com/user-attachments/assets/eee26659-ccb1-4424-bbc9-5aaf0d64e766" />



Iniciar el juego

<img width="1476" height="210" alt="Captura de pantalla 2026-11-30 182720" src="https://github.com/user-attachments/assets/1483c5a2-cad3-474f-b0ce-3bcacb958130" />




Ponerse a jugar, responde al menos dos preguntas, una correcta y una incorrecta.


<img width="1446" height="212" alt="Captura de pantalla 2026-11-30 182820" src="https://github.com/user-attachments/assets/0627d6b4-2839-4731-aa55-7da500196d49" />



<img width="1477" height="232" alt="Captura de pantalla 2026-11-30 182850" src="https://github.com/user-attachments/assets/3a7d2bb9-664b-45be-8c03-193be8ac8ddb" />







Marcar el número 2 para ver la puntuación.


<img width="1452" height="213" alt="Captura de pantalla 2026-11-30 182928" src="https://github.com/user-attachments/assets/10811b80-24fa-4202-a2cf-3b9c74010f06" />




Marcar el número 3 para cerrar ya el juego


<img width="1458" height="219" alt="Captura de pantalla 2026-11-30 182958" src="https://github.com/user-attachments/assets/97cbe546-bf07-44f1-9117-11dae78d956c" />






Codigo:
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



    
Lista de preguntas:

¿Quien escribio Cien años de soledad?|gabriel garcia marquez

¿Cual es el genero literario de Romeo y Julieta?|tragedia

¿Que obra de Miguel de Cervantes parodia las novelas de caballeria?|don quijote de la mancha

¿Quien es el autor de La metamorfosis?|franz kafka

¿Como se llama el movimiento literario hispanoamericano encabezado por Ruben Dario?|modernismo


