# Asignacion de variables
print("Variables de tipo entero")
int1 = 30
int2 = 45

int1 = 15

print(int1)
print(int2)

print("\nVariables de tipo caracter")
char1 = "Python"
char2 = char1

char1 = "Java"

print(char1)
print(char2)

print("\nVariables de tipo lista")
lista1 = [1, 2, 3, 4]
lista2 = lista1

lista1.append("Cinco")

print(lista1)
print(lista2)

print("\nVariables de tipo diccionario")
diccionario1 = {
    "nombre" : "Cristian",
    "edad" : 19
}
diccionario2 = diccionario1

diccionario1["edad"] = 20

print(diccionario1)
print(diccionario2)

# Funciones

def modificar_entero(numero):
    numero = 1000000

entero1 = 500000
modificar_entero(entero1)
print("\n")
print(entero1)

def modificar_lista(lista):
    lista.append(1000)

lista01 = [100, 200, 300, 400]
modificar_lista(lista01)
print("\n")
print(lista01)

def reasignar_lista(lista):
    lista = [1, 2, 3, 4, 5]

lista02 = [1, 2, 3, 4]
reasignar_lista(lista02)
print("\n")
print(lista02)

# EJERCICIO EXTRA

def intercambio_valor( numero_a, numero_b):
    aux = numero_a
    numero_a = numero_b
    numero_b = aux

    return numero_a, numero_b

def intercambio_mutable( lista_a, lista_b):
    lista_aux = lista_a.copy()
    lista_a[:] = lista_b
    lista_b[:] = lista_aux

numero_a = 52
numero_b = 72

numero_a, numero_b = intercambio_valor( numero_a, numero_b)

print(numero_a)
print(numero_b)

lista_a = [1, 2, 3, 4, 5]
lista_b = [5, 4, 3, 2, 1]

intercambio_mutable(lista_a, lista_b)
print(lista_a)
print(lista_b)