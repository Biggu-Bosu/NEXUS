

import os
import sys

def iniciar_nexus():
    nombre = "NEXUS"
    version = "0.1"

    print("================================")
    print(f"Sistema: {nombre}")
    print(f"Versión: {version}")
    print(f"Python: {sys.version.split()[0]}")
    print(f"Directorio actual: {os.getcwd()}")
    print("================================")

    while True:
        texto = input("interacciones basicas")

        if texto.lower() == "hola":
            print(f"hola mucho gusto soy {nombre}")
        elif texto.lower() == "ayuda":
            print("menu de ayuda")
        elif texto.lower() == "salir":
            break
    print(f"{nombre} fuera")    
        


iniciar_nexus()
