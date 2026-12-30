from datetime import datetime, time 

def tiempo():
    actual= datetime.now()
    solo_hora= actual.time().replace(microsecond=0)
    solo_fecha= actual.date()
    print("Actual:    ", actual)
    print("Solo hora: ", solo_hora)
    print("Solo fecha:", solo_fecha)
    
tiempo()

def saludar(nombre):
    print(f"hola mi nombre es {nombre}")


def mostrar_version(v):
    print(f"actualmente estamos en la version {v}")


def ayuda():
    print("(hola) saludo")
    print("(version) muestra la version actual de NEXUS")
    print("(salir) Termina la conversacion")
    print("(ayuda) Muestra este menu")

