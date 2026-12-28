from comandos import (
    saludar,
    ayuda,
    mostrar_version
)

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
        texto = input("> ").lower().strip()

        if texto == "hola":
            saludar(nombre)
        elif texto == "ayuda":    
            ayuda()
        elif texto ==  "version":
            mostrar_version(version)
        elif texto == "salir":
            break
        else:
            print("comando no valido ")
    print(f"{nombre} fuera")    
        


iniciar_nexus()
