# Datos del codigo


import random
import os
import pandas as pd

# Sonido: si pygame no está instalado o falla el audio, el juego funciona igual sin sonido
try:
    import pygame
    pygame.mixer.init()   # enciende el audio
    SONIDO = True
except Exception:
    SONIDO = False

# carpeta donde está este archivo (ahí deben estar fondo.mp3, victoria.mp3 y derrota.mp3)
carpeta = os.path.dirname(os.path.abspath(__file__))

# volumen de la música: de 0.0 (mudo) a 1.0 (máximo)
VOLUMEN = 0.3

# carga un mp3 de la carpeta y lo reproduce en bucle
def reproducir(nombre):
    if not SONIDO:
        return
    try:
        pygame.mixer.music.load(os.path.join(carpeta, nombre))
        pygame.mixer.music.set_volume(VOLUMEN)
        pygame.mixer.music.play(-1)
    except Exception:
        print(f"(No se pudo reproducir {nombre})")

# detiene cualquier sonido que esté sonando
def detener_sonido():
    if SONIDO:
        pygame.mixer.music.stop()

#diccionario para un menu de dificultad

DIFICULTADES = {
    "1": ("Fácil",   8, 10,  10),
    "2": ("Medio",   14, 18, 40),
    "3": ("Difícil", 20, 24, 99),
}

# una letra por cada fila 20 (maxima dificultad)

LETRAS = "ABCDEFGHIJKLMNOPQRST" 

# puntos que da cada casilla destapada

PUNTOS_POR_CASILLA = 10

# Sistema de registro de puntajes

def guardar(nombre, puntaje):

    # Define la ruta del archivo CSV en la carpeta del juego
    archivo_puntajes = os.path.join(carpeta, "puntajes.csv")

    # Muestra información para verificar los datos recibidos y la ubicación del archivo
    print("Nombre recibido:", repr(nombre))
    print("Puntaje recibido:", repr(puntaje))
    print("Archivo CSV:", os.path.abspath(archivo_puntajes))
    print("Carpeta del juego:", carpeta)

    # Intenta leer los puntajes existentes
    try:
        tabla = pd.read_csv(archivo_puntajes)

    # Si el archivo no existe, crea una tabla vacía
    except FileNotFoundError:
        tabla = pd.DataFrame(columns=["Nombre", "Puntaje"])

    # Agrega el nombre y el puntaje del jugador a la tabla
    tabla.loc[len(tabla)] = [nombre, puntaje]

    # Guarda la tabla actualizada en el archivo CSV
    tabla.to_csv(archivo_puntajes, index=False)

def mostrar():

    # Define la ruta del archivo CSV en la carpeta del juego
    archivo_puntajes = os.path.join(carpeta, "puntajes.csv")

    # Intenta leer los puntajes registrados
    try:
        tabla = pd.read_csv(archivo_puntajes)

        # Ordena los jugadores de mayor a menor puntaje
        tabla = tabla.sort_values(
            "Puntaje", ascending=False
        )

        # Muestra los 10 mejores resultados
        print("\n===== MEJORES 10 JUGADORES =====")
        print(tabla.head(10).to_string(index=False))

    # Informa si todavía no existen partidas registradas
    except FileNotFoundError:
        print("Aún no hay partidas registradas.")
# Menú de selección de dificultades

def elegir_dificultad():
    print("MENU BUSCAMINAS")
    print("Elige la dificultad:")
    for clave, (dificultad, filas, columnas, minas) in DIFICULTADES.items():
        print(f"  {clave}. {dificultad} = ( {filas} x {columnas}, {minas} minas )")

    while True:
        opcion = input("Opción (1-3): ")
        if opcion in DIFICULTADES:
            dificultad,filas, columnas, minas = DIFICULTADES[opcion]
            return filas, columnas, minas
        print("Opción no válida, intenta de nuevo.")


# Definiciones del juego (tablero, minas, musica, aletoriedad, etc)

# Definición del tablero

def crear_tablero(filas, columnas): #crea el tablero
    tablero = []
    for i in range(filas):
        fila = []
        for j in range(columnas):
            fila.append("#")
        tablero.append(fila)

    return tablero

def colocar_minas(filas, columnas, minas, seguro_x, seguro_y):
    tablero_minas = crear_tablero(filas, columnas)
    contador = 0

    while contador < minas:

        x = random.randint(0, filas - 1)
        y = random.randint(0, columnas - 1)

        # no se ponen minas en la primera casilla elegida ni en las de alrededor
        if abs(x - seguro_x) <= 1 and abs(y - seguro_y) <= 1:
            continue

        if tablero_minas[x][y] != "M":
            tablero_minas[x][y] = "M"
            contador += 1

    return tablero_minas

def mostrar_tablero(tablero, filas, columnas): # numeros de las columnas
    print("    ", end="")

    for j in range(columnas):
        print(str(j + 1).ljust(3), end="")
    print()

    # cada fila con su letra al inicio

    for i in range(filas):
        print(LETRAS[i] + "   ", end="")
        for j in range(columnas):
            print(tablero[i][j].ljust(3), end="")

        print()


# definicion de leer casilla
# acepta "A1" para destapar y "B A1" para poner o quitar una bandera

def leer_casilla(filas, columnas):
    while True:
        texto = input(" Jugada ( ejemplo: A1 = destapar, B A1 = bandera ): ").upper().strip()

        accion = "destapar"

        # si empieza con "B " es una bandera y la casilla es lo que sigue (ejemplo: B C4)
        if texto.startswith("B "):
            accion = "bandera"
            casilla = texto[2:].strip()
        else:
            casilla = texto

        if len(casilla) >= 2 and len(casilla) <= 3 and casilla[0] in LETRAS and casilla[1:].isdigit():
            letra = casilla[0]
            numero = casilla[1:]
            posicion_letra = LETRAS.index(letra)
            posicion_numero = int(numero) - 1
            if posicion_letra < filas and posicion_numero >= 0 and posicion_numero < columnas:
                return accion, posicion_letra, posicion_numero
            else:
                print("Casilla no válida, intenta de nuevo.")
        else:
            print("Casilla no válida, intenta de nuevo.")


def contar_minas(tablero, filas, columnas, x, y):

    contador = 0

    for i in range(x - 1, x + 2):

        for j in range(y - 1, y + 2):

            if 0 <= i < filas and 0 <= j < columnas: 

                if tablero[i][j] == "M":
                    contador += 1

    return contador

def descubrir_casilla(tablero, tablero_minas, filas, columnas, x, y):
    if tablero[x][y] != "#":
        return True
    
## si encuentra una mina termana juego

    if tablero_minas[x][y] == "M":
        return False
    
#contar minas cercanas

    numero = contar_minas(tablero_minas, filas, columnas, x, y)

    tablero[x][y] = str(numero)

    if numero == 0:
        for i in range(x - 1, x + 2):

            for j in range(y - 1, y + 2):

                if 0 <= i < filas and 0 <= j < columnas:

                    if tablero[i][j]=="#":
                        descubrir_casilla(tablero, tablero_minas, filas, columnas, i, j)


# cuenta las casillas destapadas y calcula los puntos (10 por cada una)
# una casilla destapada es la que muestra un numero (las tapadas son "#" y las banderas "B")

def contar_destapadas(tablero, filas, columnas):
    destapadas = 0

    for i in range(filas):
        for j in range(columnas):
            if tablero[i][j].isdigit():
                destapadas += 1

    puntos = destapadas * PUNTOS_POR_CASILLA

    return destapadas, puntos


# una partida completa: menu, tableros y bucle principal del juego

def jugar():

    nombre = input("Ingresa tu nombre: ").strip()

    # va a aparecer el menu de dificultad y el usuario va a elegir una dificultad
    # y se van a crear los tableros

    reproducir("fondo.mp3")   # música de fondo (en bucle) mientras se juega

    filas, columnas, minas = elegir_dificultad()

    tablero = crear_tablero(filas, columnas)

    # las minas se colocan después de la primera jugada, para que esa casilla sea segura
    tablero_minas = None

    mostrar_tablero(tablero, filas, columnas)

    # este while True es el bucle principal del juego, donde se lee la jugada del usuario:
    # - Si es una bandera ("B C4"), se pone o se quita la bandera "B" en esa casilla.
    # - Si es destapar ("C4") y hay una mina, se termina el juego y se muestra el tablero final
    #   con todas las minas descubiertas "X".
    # - Si es destapar y no hay una mina, se cuenta el número de minas cercanas
    #   y se actualiza el tablero con ese número.

    while True:

        accion, x, y = leer_casilla(filas, columnas)

        # primera vez que se destapa una casilla: ahora sí se colocan las minas, lejos de ella
        if accion == "destapar" and tablero_minas is None and tablero[x][y] == "#":
            tablero_minas = colocar_minas(filas, columnas, minas, x, y)

        if accion == "bandera":

            if tablero[x][y] == "#":
                tablero[x][y] = "B"

            elif tablero[x][y] == "B":
                tablero[x][y] = "#"

            else:
                print("Esa casilla ya está destapada, no se le puede poner bandera.")

            mostrar_tablero(tablero, filas, columnas)

        elif tablero[x][y] == "B":

            print("Esa casilla tiene bandera. Quítala primero con: B", LETRAS[x] + str(y + 1))

        elif tablero_minas is not None and tablero_minas[x][y] == "M":

            print("¡BOOM! Encontraste una mina.")

            for i in range(filas):

                for j in range(columnas):

                    if tablero_minas[i][j] == "M":
                        tablero[i][j] = "X"

            print("\nTablero final:")
            mostrar_tablero(tablero, filas, columnas)

            destapadas, puntos = contar_destapadas(tablero, filas, columnas)
            print("Casillas destapadas:", destapadas)
            print("Puntos finales:", puntos)

            reproducir("derrota.mp3")   # suena el sonido de derrota

            break
        else:

            descubrir_casilla(
            tablero, tablero_minas, filas, columnas, x, y)

            numero = contar_minas(
                tablero_minas, filas, columnas, x, y
            )

            tablero[x][y] = str(numero)

            mostrar_tablero(tablero, filas, columnas)

            print("Minas cercanas:", numero)

            destapadas, puntos = contar_destapadas(tablero, filas, columnas)

            print("Casillas destapadas:", destapadas, "| Puntos:", puntos)

            # condicion de victoria: se ganan cuando estan destapadas todas las casillas
            # que no tienen mina (total de casillas - minas)

            if destapadas == filas * columnas - minas:

                print("¡GANASTE! Destapaste todas las casillas sin mina.")

                for i in range(filas):

                    for j in range(columnas):

                        if tablero_minas[i][j] == "M":
                            tablero[i][j] = "X"

                print("\nTablero final:")
                mostrar_tablero(tablero, filas, columnas)

                print("Puntos finales:", puntos)

                reproducir("victoria.mp3")   # suena el sonido de victoria

                break
            
    guardar(nombre, puntos)

    print("\n¡Tu resultado ha sido guardado!")

    mostrar()



# pregunta si quiere volver a jugar (True) o cerrar el programa (False)

def preguntar_volver_a_jugar():
    while True:
        respuesta = input("¿Volver a jugar? (s = sí, n = cerrar el programa): ").lower().strip()
        if respuesta == "s":
            return True
        if respuesta == "n":
            return False
        print("Respuesta no válida, escribe s o n.")


# Programa principal

volver = True

while volver:
    jugar()
    volver = preguntar_volver_a_jugar()

detener_sonido()   # corta el sonido antes de cerrar el programa