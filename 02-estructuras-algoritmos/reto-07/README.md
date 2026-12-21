# Reto 07 — Pilas y Colas (Stacks & Queues)

## Descripción

En este reto se estudian e implementan dos estructuras de datos fundamentales en programación: **pilas (Stacks)** y **colas (Queues)**.

El objetivo es comprender su funcionamiento, conocer sus operaciones principales y utilizarlas para resolver problemas prácticos mediante Python.

## Objetivos de aprendizaje

- Comprender el funcionamiento de las pilas y las colas.
- Diferenciar los principios LIFO y FIFO.
- Implementar las operaciones principales de cada estructura.
- Controlar errores al intentar acceder a estructuras vacías.
- Conocer y utilizar `collections.deque`.
- Aplicar pilas y colas en simulaciones prácticas.

## 1. Pilas (Stacks)

Una pila es una estructura de datos que sigue el principio **LIFO (Last In, First Out)**: el último elemento en entrar es el primero en salir.

### Operaciones principales

| Operación | Python | Descripción |
| PUSH      | `append()` | Agrega un elemento al final. |
| POP       | `pop()` | Extrae el último elemento. |
| PEEK      | `[-1]` | Consulta el último elemento sin extraerlo. |
| CLEAR        | `clear()` | Elimina todos los elementos. |

### Ejemplo

pila = [1, 2, 3]

pila.append(4)  # PUSH
pila.pop()      # POP
print(pila[-1]) # PEEK
pila.clear()    # CLEAR


### Manejo de errores

Cuando una pila está vacía, intentar extraer o consultar un elemento produce un `IndexError`.

Se puede controlar mediante `try` y `except`:

pila = []

try:
    pila.pop()
except IndexError:
    print("Pila vacía. No hay elementos que extraer.")


## 2. Colas (Queues)

Una cola es una estructura de datos que sigue el principio **FIFO (First In, First Out)**: el primer elemento en entrar es el primero en salir.

### Operaciones principales

| Operación | Python     | Descripción |
| ENQUEUE   | `append()` | Agrega un elemento al final. |
| DEQUEUE   | `popleft()`| Extrae el primer elemento. |
| PEEK      | `[0]`      | Consulta el primer elemento sin extraerlo. |
| CLEAR     | `clear()`  | Elimina todos los elementos. |

### Implementación con listas

Es posible utilizar listas para implementar colas:

cola = [1, 2, 3]

cola.append(4)  # ENQUEUE
cola.pop(0)     # DEQUEUE
print(cola[0])  # PEEK

Sin embargo, `pop(0)` requiere desplazar los elementos restantes de la lista.

### Implementación con deque

Para implementar colas se recomienda utilizar `deque` del módulo `collections`.

from collections import deque

cola = deque([1, 2, 3])

cola.append(4)  # ENQUEUE
cola.popleft()  # DEQUEUE
print(cola[0])  # PEEK

**Ventaja:** `deque` permite insertar y retirar elementos de ambos extremos sin desplazar los elementos restantes, por lo que resulta más eficiente para implementar colas.

### Manejo de errores

from collections import deque

cola = deque()

try:
    cola.popleft()
except IndexError:
    print("Cola vacía. No hay elementos que extraer.")

## 3. Dificultad extra

### 3.1 Simulador de páginas web

Se implementó un simulador de navegación web utilizando dos pilas:

- `pila_anterior`: almacena el historial de navegación y la página actual.
- `pila_posterior`: almacena las páginas disponibles para avanzar después de retroceder.

**Funcionamiento:**

- Introducir el nombre de una página permite visitarla.
- `ATRAS` permite regresar a la página anterior.
- `SIGUIENTE` permite avanzar a la página posterior.
- `SALIR` finaliza el simulador.

**Consideraciones importantes:**

- Se controla cuando no existen páginas anteriores o posteriores.
- Al visitar una página nueva después de retroceder, se limpia el historial posterior con `clear()`.
- Se conserva el nombre original de las páginas.
- Se utilizan dos pilas para gestionar el historial.

### 3.2 Simulador de impresiones

Se implementó un simulador de una impresora compartida utilizando una cola `deque`.

**Funcionamiento:**

- Introducir el nombre de un documento lo agrega al final de la cola.
- `IMPRIMIR` extrae e imprime el primer documento pendiente.
- `SALIR` finaliza el simulador.

**Consideraciones importantes:**

- Se utiliza `append()` para agregar documentos.
- Se utiliza `popleft()` para retirar el documento que corresponde imprimir.
- Se consulta el primer documento pendiente mediante `[0]`.
- Se controla cuando la cola de impresión está vacía.
- Se muestra el documento impreso y los documentos pendientes.

## 4. Conceptos y herramientas utilizados

- Listas (`list`).
- Colas de doble extremo (`collections.deque`).
- Funciones (`def`).
- Condicionales (`if`, `elif`, `else`).
- Estructuras de selección (`match`).
- Ciclos (`while`, `for`).
- Manejo de excepciones (`try`, `except`).
- Métodos `append()`, `pop()`, `popleft()` y `clear()`.
- Funciones `len()` y `print()`.
- Entrada de datos mediante `input()`.

## 5. Conclusiones

Este reto permitió comprender cómo funcionan las pilas y las colas, así como sus diferencias y aplicaciones.

Se aprendió que las pilas siguen el principio LIFO, mientras que las colas siguen el principio FIFO.

También se identificó la importancia de utilizar estructuras de datos adecuadas según el problema que se desea resolver. En particular, `deque` ofrece una alternativa eficiente para trabajar con colas en Python.

Finalmente, los simuladores de navegación web e impresión permitieron aplicar los conocimientos adquiridos en situaciones prácticas.



**Estado:** Reto completado.

**Ruta:** 02-estructuras-algoritmos/reto-07/

**Lenguaje:** Python