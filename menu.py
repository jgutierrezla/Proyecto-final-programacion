import os, pygame

carpeta = os.path.dirname(os.path.abspath(__file__))
pygame.mixer.init()

archivos = {"1": "fondo.mp3", "2": "victoria.mp3", "3": "derrota.mp3"}

while True:
    op = input("1=Fondo  2=Victoria  3=Derrota  S=Salir: ").strip().upper()
    if op in archivos:
        pygame.mixer.music.load(os.path.join(carpeta, archivos[op]))
        pygame.mixer.music.play(-1 if op == "1" else 0)  # fondo en bucle, el resto una vez
    elif op == "S":
        break