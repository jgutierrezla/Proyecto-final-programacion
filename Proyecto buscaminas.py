DIFICULTADES = {
    "1": ("Fácil",   8, 10,  10),
    "2": ("Medio",   14, 18, 40),
    "3": ("Difícil", 20, 24, 99),
}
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

