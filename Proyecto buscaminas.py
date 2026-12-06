# Datos del codigo

import random

DIFICULTADES = {
    "1": ("Fácil",   8, 10,  10),
    "2": ("Medio",   14, 18, 40),
    "3": ("Difícil", 20, 24, 99),
}


LETRAS = "ABCDEFGHIJKLMNOPQRST" # una letra por cada fila 20 (maxima dificultad)

# Menú de selección de dificultades

def elegir_dificultad():
    print("MENU BUSCAMINAS")
    print("Elige la dificultad:")
    for clave, (dificultad, filas, columnas, minas) in DIFICULTADES.items():
        print(f"  {clave}. {dificultad} ({filas}x{columnas}, {minas} minas)")

    while True:
        opcion = input("Opción (1-3): ")
        if opcion in DIFICULTADES:
            dificultad,filas, columnas, minas = DIFICULTADES[opcion]
            return filas, columnas, minas
        print("Opción no válida, intenta de nuevo.")


# Definiciones del juego (tablero, minas, musica, aletoriedad)

# Definición del tablero

def crear_tablero(filas, columnas): #crea el tablero
    tablero = []
    for i in range(filas):
        fila = []
        for j in range(columnas):
            fila.append("#")
        tablero.append(fila)

    return tablero

def colocar_minas(filas, columnas, minas):
    tablero_minas = crear_tablero(filas, columnas)
    contador = 0

    while contador < minas:

        x = random.randint(0, filas - 1)
        y = random.randint(0, columnas - 1)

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

def leer_casilla(filas, columnas):
    while True:
        casilla = input("seleccione una casilla (ejemplo: A1): ").upper()
        if len(casilla) >= 2 and len(casilla) <= 3 and casilla[0] in LETRAS and casilla[1:].isdigit():
            letra = casilla[0]
            numero = casilla[1:]
            posicion_letra = LETRAS.index(letra)
            posicion_numero = int(numero) - 1
            if posicion_letra < filas and posicion_numero >= 0 and posicion_numero < columnas:
                return posicion_letra, posicion_numero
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

def descubir_casilla(tablero, tablero_minas, filas, columnas, x, y):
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
                        descubir_casilla(tablero, tablero_minas, filas, columnas, i, j)


                     

filas, columnas, minas = elegir_dificultad()

tablero = crear_tablero(filas, columnas)

tablero_minas = colocar_minas(filas, columnas, minas)

mostrar_tablero(tablero, filas, columnas)

#siempre pregunte casilla si no se ha perdido
jugando = True
while jugando:
    x, y = leer_casilla(filas, columnas)

    if tablero_minas[x][y] == "M":

        print("¡BOOM! Encontraste una mina.")
        jugando = False

    else:
        numero = contar_minas(tablero_minas, filas, columnas, x, y)

        tablero[x][y] = str(numero)

        print("\nTablero actualizado:")
        mostrar_tablero(tablero, filas, columnas)

        print("Minas cercanas:", numero)