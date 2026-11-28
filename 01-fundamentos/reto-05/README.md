# Reto 05 — Valor y referencia

**Roadmap:** [MoureDev - Retos de programación](https://github.com/mouredev/roadmap-retos-programacion)

**Lenguaje:** Python  
**Categoría:** Fundamentos de Python  
**Estado:** Completado

## Objetivo

Comprender cómo funciona la asignación de variables, la mutabilidad e inmutabilidad de los objetos y el comportamiento de los argumentos al pasarlos a funciones en Python.

## Conceptos aprendidos

- **Mutabilidad e inmutabilidad:** diferencias entre objetos que permiten modificar su contenido y aquellos que no.
- **Referencias a objetos:** las variables en Python son nombres que hacen referencia a objetos.
- **Asignación de variables:** asignar una variable a otra no necesariamente crea una copia independiente.
- **Paso de argumentos:** Python utiliza el mecanismo de asignación de objetos (*call by sharing*).
- **Ámbito local:** las variables definidas como parámetros tienen un ámbito local dentro de las funciones.
- **Identidad de objetos:** utilización de `id()` e `is`.
- **Copias superficiales:** utilización de `copy()` para crear copias independientes de listas.
- **Slicing:** modificación del contenido de una lista mediante `[:]`.

## Ejercicios realizados

### 1. Asignación de variables

Se implementaron ejemplos con los siguientes tipos de datos:

- `int`
- `str`
- `list`
- `dict`

Se comprobó cómo se comportan las variables al reasignarlas o modificar los objetos a los que hacen referencia.

### 2. Modificación de argumentos mediante funciones

Se desarrollaron tres funciones:

- `modificar_entero()`: demuestra que reasignar un parámetro entero no modifica la variable externa.
- `modificar_lista()`: demuestra que modificar una lista dentro de una función afecta al objeto original.
- `reasignar_lista()`: demuestra que reasignar un parámetro mutable no modifica la referencia externa.

### 3. Ejercicio extra: intercambio de valores

Se implementaron dos funciones:

- `intercambio_valor()`: intercambia dos valores y devuelve el resultado mediante `return`.
- `intercambio_mutable()`: intercambia el contenido de dos listas mediante copias superficiales y slicing.

## Conclusiones

Python utiliza un modelo de asignación de objetos (*call by sharing*), por lo que es importante distinguir entre modificar un objeto y reasignar una variable.

Los objetos mutables permiten modificar su contenido desde diferentes referencias, mientras que los objetos inmutables no permiten alterar su estado.

El desarrollo de este reto permitió comprender mejor el modelo de objetos de Python y sus diferencias respecto al manejo de memoria y punteros en C.

## Ejecución

python main.py

**Completado**