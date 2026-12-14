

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
        texto = input("> ").lower()

        if texto == "hola":
            print(f"hola mucho gusto soy {nombre}")
        elif texto == "ayuda":
            print("(hola) saludo")
            print("(version) muestra la version actual de NEXUS")
            print("(salir) Termina la conversacion")
            print("(ayuda) Muestra este menu")
        elif texto ==  "version":
             print(f"Versión: {version}")
        elif texto == "salir":
            break
        else:
            print("comando no valido ")
    print(f"{nombre} fuera")    
        


iniciar_nexus()
