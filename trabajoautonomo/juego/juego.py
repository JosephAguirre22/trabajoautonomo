# Generador de contrasenas de autonomo 2

#el import random me ayuda con una libreria de python que permite hacer cosas al azar 
import random

# requisitos de caracteres
mayusculas = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
minusculas = "abcdefghijklmnopqrstuvwxyz"
numeros = "0123456789"
simbolos = "!@#$%&*?-_;"

# Variable booleana que controla si el programa sigue
continuar = True

while continuar:
    print("-GENERADOR DE CONTRASENAS-")

    
    longitud = int(input("De cuantos caracteres la quieres? "))

    # Preguntar que tipos incluir (se guarda True o False)
    usar_mayus = input("Quieres mayusculas? (s/n): ") == "s"
    usar_minus = input("Quieres minusculas? (s/n): ") == "s"
    usar_nums = input("Quieres numeros? (s/n): ") == "s"
    usar_simbolos = input("Quieres simbolos? (s/n): ") == "s"

    # Juntar en un solo texto los caracteres elegidos
    permitidos = ""
    if usar_mayus:
        permitidos = permitidos + mayusculas
    if usar_minus:
        permitidos = permitidos + minusculas
    if usar_nums:
        permitidos = permitidos + numeros
    if usar_simbolos:
        permitidos = permitidos + simbolos

    # Revisar que se haya elegido al menos un tipo
    if permitidos == "":
        print("Tienes que elegir al menos un tipo de caracter.")
    else:
        # Crear la contrasena caracter por caracter con random.choice() que permite escoger caracteres al azar de los que se encuentran en permitidos
        contrasena = ""
        for i in range(longitud):
            contrasena = contrasena + random.choice(permitidos)

        print("Tu contrasena es:", contrasena)
