

import os
import sys

def iniciar_nexus():
    nombre = "NEXUS"
    version = "0.1"

    def saludar(nombre):
        print(f"hola mi nombre es {nombre}")
    def sistema(v):
        print(f"actualmente estamos en la version {v}")
    def ayuda():
        print("(hola) saludo")
        print("(version) muestra la version actual de NEXUS")
        print("(salir) Termina la conversacion")
        print("(ayuda) Muestra este menu")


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
            sistema(version)
        elif texto == "salir":
            break
        else:
            print("comando no valido ")
    print(f"{nombre} fuera")    
        


iniciar_nexus()
