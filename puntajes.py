import pandas as pd

def guardar(nombre, puntaje):
    try:
        tabla = pd.read_csv("puntajes.csv")
    except FileNotFoundError:
        tabla = pd.DataFrame(columns=["Nombre", "Puntaje"])

    tabla.loc[len(tabla)] = [nombre, puntaje]
    tabla.to_csv("puntajes.csv", index=False)


def mostrar():
    try:
        tabla = pd.read_csv("puntajes.csv")
        print(tabla.sort_values("Puntaje", ascending=False).head(10))
    except FileNotFoundError:
        print("Aún no hay partidas.")