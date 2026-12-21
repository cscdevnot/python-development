from collections import deque

## Concepto de clase

class Estudiante:

    def __init__(self, nombre, edad, carrera, universidad):

        self.nombre = nombre
        self.edad = edad
        self.carrera = carrera
        self.universidad = universidad

    def mostrar_informacion(self):

        print(self.nombre)
        print(self.edad)
        print(self.carrera)
        print(self.universidad)

estudiante1 = Estudiante("Cristian", 20, "IA", "ESCOM")
estudiante2 = Estudiante("Jorge", 19, "ISC", "ESCOM")

estudiante2.edad = 20

estudiante1.mostrar_informacion()
estudiante2.mostrar_informacion()


## Dificultad extra

class Stack:

    def __init__(self):

        self.pila = []

    def push(self, objeto):
        self.pila.append(objeto)

    def pop(self):

        if len(self.pila) == 0:
            print("Pila vacia.")
        else:
            return self.pila.pop()

    def peek(self):
        if len(self.pila) == 0:
            print("Pila vacia.")
        else:
            return self.pila[-1]

    def mostrar_pila(self):
        print(self.pila)

    def cantidad_elementos(self):
        return len(self.pila)

class Queue:

    def __init__(self):

        self.cola = deque()

    def enqueue(self, objeto):
        self.cola.append(objeto)

    def dequeue(self):
        if len(self.cola) == 0:
            print("Cola vacia.")
        else:
            return self.cola.popleft()

    def peek(self):
        if len(self.cola) == 0:
            print("Cola vacia.")
        else:
            return self.cola[0]

    def mostrar_cola(self):
        print(list(self.cola))

    def cantidad_elementos(self):
        return len(self.cola)
