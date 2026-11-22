## Operaciones fundamentales con cadenas
cadena = "Aprender python requiere practica"
print(f"Cadena : {cadena}")

# Indexacion y slicing
print("\n//Indexacion y slicing")

print(f"cadena[0]: {cadena[0]}")
print(f"cadena[1]: {cadena[1]}")
print(f"cadena[-1]: {cadena[-1]}")
print("\n")
print(f"cadena[0:8]: {cadena[0:8]}")
print(f"cadena[0:15]: {cadena[0:15]}")
print(f"cadena[15:]: {cadena[15:]}")
print(f"cadena[::-1]: {cadena[::-1]}")

# Longitud, concatenacion y repeticion
print("\n//Longitud, concatenacion y repeticion")

print(f"Longitud (len(cadena)): {len(cadena)}")
print(f"Concatenacion (cadena + ' todos los dias'): {cadena + " todos los dias"}")
print(f"Repeticion ('python ' * 5): {"python " * 5}")

# Recorrido
print("\n//Recorrido")

for indice, caracter in enumerate(cadena):
    print(f"Posicion {indice}: {caracter}")

## Manipulacion de cadenas 
cadena2 = "   Python es un lenguaje de programacion. Python es interesante.   "
print(f"Cadena: {cadena2}")

# Cadena a mayusculas
print("\n//Cadena a mayusculas")
print(f"cadena.upper(): {cadena2.upper()}")

# Cadena a minusculas
print("\n//Cadena a minusculas")
print(f"cadena.lower(): {cadena2.lower()}")

# Cadena con primera letra en mayuscula
print("\n//Cadena con primera letra en mayuscula")
print(f"cadena.capitalize(): {cadena2.capitalize()}")

# Cadena con primera letra de cada palabra en mayusculas
print("\n//Cadena con primera letra de cada palabra en mayusculas")
print(f"cadena.title(): {cadena2.title()}")

# Cadena invirtiendo mayusculas y minusculas
print("\n//Cadena invirtiendo mayusculas y minusculas")
print(f"cadena.swapcase(): {cadena2.swapcase()}")

# Cadena eliminando espacios exteriores
print("\n//Cadena eliminando espacios exteriores")
print(f"cadena.strip(): {cadena2.strip()}")

# Cadena reemplazando caracteres o fragmentos
print("\n//Cadena reemplazando caracteres o fragmentos")
print(f"cadena.replace('Python', 'Java'): {cadena2.replace("Python", "Java")}")

# Cadena apariciones de caracteres o fragmentos
print("\n//Cadena conteo de caracteres o fragmentos")
print(f"cadena.count('Python'): {cadena2.count("Python")}")

# Cadena buscar subcadena
print("\n//Cadena buscar subcadena")
print(f"cadena.find('programacion'): {cadena2.find("programacion")}")

# Cadena division
print("\n//Cadena division")
cadena_dividida = cadena2.split()
print(f"cadena.split(): {cadena_dividida}")

# Cadena union
print("\n//Cadena union")
cadena_unida = " - ".join(cadena_dividida)
print(f"' - '.join(cadena_divida): {cadena_unida}")

# Verificacion
print("\n//Verificacion")
print(f"cadena.startswith('Python'): {cadena2.startswith("Python")}")
print(f"cadena.endswith('interesante.): {cadena2.endswith("interesante.")}")
print(f"cadena.isalpha(): {cadena2.isalpha()}")
print(f"cadena.isdigit(): {cadena2.isdigit()}")
print(f"cadena.isalnum(): {cadena2.isalnum()}")

print("\n//Verificacion con texto sin espacios")
print(f"cadena.strip().startswith('Python'): {cadena2.strip().startswith("Python")}")
print(f"cadena.strip().endswith('interesante.): {cadena2.strip().endswith("interesante.")}")
print(f"cadena.strip().isalpha(): {cadena2.strip().isalpha()}")
print(f"cadena.strip().isdigit(): {cadena2.strip().isdigit()}")
print(f"cadena.strip().isalnum(): {cadena2.strip().isalnum()}")

## Ejercicio Extra
def es_palindroma(palabra):
    if palabra == palabra[::-1]:
        print(f"{palabra} es palindroma")
    else:
        print(f"{palabra} no es palindroma")

def son_anagramas(palabra1, palabra2):
    p1 = palabra1.lower().replace(" ", "")
    p2 = palabra2.lower().replace(" ", "")

    if sorted(p1) == sorted(p2):
        print("Las palabras son anagramas")
    else:
        print("Las palabras no son anagramas")

def es_isograma(palabra):
    p = palabra.lower()

    if len(p) == len(set(p)):
        print(f"{palabra} es isograma")
    else:
        print(f"{palabra} no es isograma")

def menu():
    print("1. Introducir palabras")
    print("2. Salir")

def programa():
    palabra1 = input("Ingrese la primer palabra: ")
    palabra2 = input("Ingrese la segunda palabra: ")
    print("\n")
    es_palindroma(palabra1)
    es_palindroma(palabra2)
    son_anagramas(palabra1, palabra2)
    es_isograma(palabra1)
    es_isograma(palabra2)

opcion = 0

while opcion != 2:

    print("\nTIPO DE PALABRAS")
    menu()

    try:
        opcion = int(input("Seleccione una opcion: "))
    except ValueError:
        print("Solo se aceptan numeros en las opciones del menu.")
        continue

    match opcion:
        case 1:
            programa()

        case 2:
            print("Gracias por utilizar el programa.")

        case _:
            print("Opcion invalida")    