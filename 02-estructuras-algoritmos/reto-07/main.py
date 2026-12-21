from collections import deque

## Funciones pilas

pila = ["Jose", 15, 9.88, False]
pila_vacia = []
print(f"Pila original: {pila}")
print(f"Pila vacia: {pila_vacia}")

# Funcion PUSH (append)

pila.append("O+")
print(f"Funcion PUSH agregando O+: {pila}")

# Funcion POP (pop)

print(f"Funcion POP sacando O+: {pila.pop()}")

# Funcion PEEK ([-1])

print(f"Funcion PEEK consultando False: {pila[-1]}")

# Funcion liberar pila (clear)

pila.clear()
print(f"Pila liberada: {pila}")

# Funcion pila vacia 

if not pila:
    print("Pila vacia")

## Excepcion POP pilas vacias

try:
    pila_vacia.pop()
except IndexError:
    print("Pila vacia. No hay elementos que extraer.")

## Excepcion PEEK pilas vacias

try:
    print(pila_vacia[-1])
except IndexError:
    print("Pila vacia. No hay elemento superior.")


## Funciones colas

cola = [1, 2, 3, 4, 5, 6]
print(f"Cola original: {cola}")

# Funcion ENQUEUE (append)
cola.append(7)
print(f"Funcion ENQUEUE agregando 7: {cola}")

# Funcion DEQUEUE (pop)

print(f"Funcion DEQUEUE sacando 1: {cola.pop(0)}")

# Funcion PEEK (cola[0])

print(f"Funcion PEEK consultando 2: {cola[0]}")

# Funcion liberar cola

cola.clear()
print(f"Cola liberada: {cola}")

# Funcion cola vacia

if not cola:
    print("Cola vacia")


## Funciones cola_collections deque

cola_collections = deque([1, 2, 3, 4, 5])
cola_collections_vacia = deque([])

# Funcion ENQUEUE (append)
cola_collections.append(6)
print(cola_collections)

# Funcion DEQUEUE (popleft)
cola_collections.popleft()
print(cola_collections)

# Funcion PEEK 
print(cola_collections[0])

## Excepcion DEQUEUE cola vacia

try:
    cola_collections_vacia.popleft()
except IndexError:
    print("Cola vacia. No hay elementos que extraer.")

## Excepcion PEEK cola vacia

try:
    print(cola_collections_vacia[0])
except IndexError:
    print("Cola vacia. No hay elemento superior.")


## DIFICULTAD EXTRA

# Simulador de Paginas

pila_anterior = []
pila_posterior = []

def menu_paginas(pagina):
    
    print(f"Ustes se encuentra en la pagina: {pagina}")
    print("Introduzco una de las siguientes opciones:")
    print("""\n- Si quiere ir a la pagina anterior introduzca "ATRAS".""")
    print("""- Si quiere ir a la pagina posterior introduzca "SIGUIENTE".""")
    print("""- Cualquier otro texto se tomara como nombre de una pagina.""")
    print("""\n Si desea salir del simulador introduzca "SALIR".""")

def pop_anterior(pagina):

    if len(pila_anterior) == 1:
        print("No hay una pagina anterior a esta")
        return pila_anterior[-1]

    try:
        pila_posterior.append(pila_anterior.pop())
        pagina_anterior = pila_anterior[-1]

    except IndexError:
        print("Error. No hay ninguna pagina anterior registrada.")
        return pagina
    else:
        return pagina_anterior

def pop_posterior(pagina):

    try:
        pila_anterior.append(pila_posterior.pop())
        pagina_posterior = pila_anterior[-1]
    except IndexError:
        print("Error. No hay ninguna pagina posterior.")
        return pagina
    else:
        return pagina_posterior

def simularPaginas():

    up_opcion = None
    opcion = None
    pagina = None

    print("---- SIMULADOR DE PAGINAS CON PILAS ----")

    while up_opcion != "SALIR":

        print("\n")
        menu_paginas(pagina)
        opcion = input("Introduzca su opcion: ")
        up_opcion = opcion.upper()

        match up_opcion:
            case "ATRAS":
                pagina = pop_anterior(pagina)

            case "SIGUIENTE":
                pagina = pop_posterior(pagina)

            case "SALIR":
                print("Gracias por ocupar el simulador.")

            case _:
                pagina = opcion
                pila_anterior.append(pagina)
                pila_posterior.clear()


from collections import deque

# Simulador de impresiones

cola_imprimir = deque()


def menu_impresiones(nombre, esperando):

    print(f"\nDocumento impreso: {nombre if nombre else 'Ninguno'}")
    print(f"Documento esperando a ser impreso: {esperando if esperando else 'Ninguno'}")

    print("\nIntroduzca una de las siguientes opciones:")
    print('- Si desea imprimir introduzca "IMPRIMIR".')
    print("- Cualquier otro texto se agregará a la cola de impresión.")
    print('- Si desea salir introduzca "SALIR".')

    print(f"\nDocumentos pendientes: {list(cola_imprimir)}")


def dequeue():

    if not cola_imprimir:
        print("La cola de impresión se encuentra vacía.")
        return None

    valor = cola_imprimir.popleft()
    return valor


def simularImpresiones():

    up_opcion = None
    documento = None
    documento_esperando = None

    print("---- SIMULADOR DE IMPRESIONES CON COLAS ----")

    while up_opcion != "SALIR":

        if cola_imprimir:
            documento_esperando = cola_imprimir[0]
        else:
            documento_esperando = None

        menu_impresiones(documento, documento_esperando)

        opcion = input("Introduzca su opción: ")
        up_opcion = opcion.upper()

        match up_opcion:

            case "IMPRIMIR":
                documento = dequeue()

            case "SALIR":
                print("Gracias por ocupar el simulador de impresiones.")

            case _:
                cola_imprimir.append(opcion)
                documento = None

# Programa completo

def menu():
    print("1. Simulador de paginas web.")
    print("2. Simulador de cola de impresiones.")
    print("3. Salir.")

def programa():

    opcion = None
    print("---- PROGRAMAS DE PILAS Y COLAS ----")
    
    while opcion != 3:

        menu()

        try:
            opcion = int(input("Seleccione una opcion: "))
        except ValueError:
            print("Solo se aceptan numeros en las opciones del menu.")
            continue

        match opcion:

            case 1:
                simularPaginas()

            case 2:
                simularImpresiones()

            case 3:
                print("Gracias por ocupar este programa.")

            case _:
                print("Opcion Invalida.")

programa()