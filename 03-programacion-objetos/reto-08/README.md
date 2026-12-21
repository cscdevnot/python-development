# Reto #08 - Clases

## Objetivo

Explorar el concepto de programación orientada a objetos (POO) mediante la creación de clases en Python, utilizando inicializadores, atributos y métodos. Además, implementar las estructuras de datos **Stack (Pila)** y **Queue (Cola)** mediante clases.

## Conceptos aprendidos

- Clases y objetos.
- Instancias de una clase.
- Inicializadores mediante `__init__()`.
- Atributos de instancia.
- Uso de `self`.
- Métodos de instancia.
- Referencias a objetos.
- Modificación de atributos.
- Diferencia entre `return` y `print`.
- Estructuras de datos mediante programación orientada a objetos.
- Uso de `deque` de la biblioteca `collections`.

## Ejercicio principal: Clase Estudiante

Se implementó una clase llamada `Estudiante` con los siguientes atributos:

- `nombre`
- `edad`
- `carrera`
- `universidad`

Se utilizó el método `__init__()` para inicializar los atributos y se creó el método `mostrar_informacion()` para imprimir los datos de cada estudiante.

También se crearon dos instancias diferentes y se practicó la modificación de atributos después de su inicialización.

## Desafío extra: Stack y Queue

Se implementaron dos clases para representar estructuras de datos lineales.

### 1. Stack (Pila)

Estructura de tipo **LIFO (Last In, First Out)**, donde el último elemento ingresado es el primero en salir.

**Métodos implementados:**

| Método                 | Descripción |
| `__init__()`           | Inicializa una pila vacía. |
| `push(objeto)`         | Añade un elemento al tope. |
| `pop()`                | Elimina y devuelve el último elemento. |
| `peek()`               | Consulta el elemento del tope sin eliminarlo. |
| `mostrar_pila()`       | Imprime todos los elementos. |
| `cantidad_elementos()` | Devuelve la cantidad de elementos. |

Se utilizó una lista de Python como estructura de almacenamiento.

### 2. Queue (Cola)

Estructura de tipo **FIFO (First In, First Out)**, donde el primer elemento ingresado es el primero en salir.

**Métodos implementados:**

| Método                 | Descripción |
| `__init__()`           | Inicializa una cola vacía. |
| `enqueue(objeto)`      | Añade un elemento al final. |
| `dequeue()`            | Elimina y devuelve el primer elemento. |
| `peek()`               | Consulta el primer elemento sin eliminarlo. |
| `mostrar_cola()`       | Imprime todos los elementos. |
| `cantidad_elementos()` | Devuelve la cantidad de elementos. |

Se utilizó `deque` del módulo `collections` para almacenar los elementos.

## Manejo de estructuras vacías

Se incorporaron comprobaciones para evitar intentar consultar o eliminar elementos cuando las estructuras están vacías.

En estos casos se muestra un mensaje indicando que la pila o la cola está vacía.

## Aprendizajes y conclusiones

Este reto permitió comprender los fundamentos de la programación orientada a objetos y la manera en que las clases permiten organizar datos y comportamientos dentro de una misma estructura.

También se reforzaron los conocimientos del reto anterior sobre pilas y colas, trasladando su implementación a clases y comprendiendo cómo los métodos modifican el estado de cada instancia.

Finalmente, se practicó la diferencia entre crear nuevas instancias, compartir referencias a objetos y modificar sus atributos.

## Tecnologías utilizadas

- Python 3
- Biblioteca estándar `collections`
- Estructuras de datos: listas y `deque`

**Estado:** Completado.