# Reto #04 — Cadenas de caracteres (Strings)

## Descripción

Este reto tiene como objetivo comprender y aplicar las principales operaciones que ofrece Python para trabajar con cadenas de caracteres (`str`).

Se exploran operaciones de acceso, extracción, concatenación, repetición, recorrido, transformación, búsqueda y verificación de texto. Además, se desarrolla un ejercicio adicional para analizar palabras mediante algoritmos que permiten identificar palíndromos, anagramas e isogramas.

## Objetivos de aprendizaje

- Comprender el funcionamiento de las cadenas de caracteres en Python.
- Aplicar indexación y slicing para acceder a fragmentos de texto.
- Utilizar métodos integrados para transformar y analizar cadenas.
- Comprender la inmutabilidad de los objetos `str`.
- Recorrer cadenas mediante estructuras iterativas.
- Utilizar funciones para organizar la lógica de un programa.
- Aplicar estructuras de datos y algoritmos para resolver problemas de análisis de palabras.

## Conceptos y operaciones implementadas

### 1. Operaciones fundamentales

Se utilizan las siguientes operaciones:

| Operación | Descripción |
|---|---|
| Indexación (`[]`) | Acceder a caracteres mediante índices positivos y negativos. |
| Slicing (`[:]`) | Extraer fragmentos de una cadena. |
| `len()` | Obtener la longitud de una cadena. |
| Concatenación (`+`) | Unir dos o más cadenas. |
| Repetición (`*`) | Repetir una cadena determinada cantidad de veces. |
| `enumerate()` | Recorrer una cadena obteniendo el índice y el carácter correspondiente. |

También se utiliza `[::-1]` para invertir una cadena mediante slicing.

### 2. Manipulación de cadenas

Se implementan diferentes métodos integrados de Python:

| Método | Descripción |
|---|---|
| `upper()` | Convierte todos los caracteres a mayúsculas. |
| `lower()` | Convierte todos los caracteres a minúsculas. |
| `capitalize()` | Convierte el primer carácter a mayúscula y el resto a minúsculas. |
| `title()` | Convierte la primera letra de cada palabra a mayúscula. |
| `swapcase()` | Invierte las mayúsculas y minúsculas. |
| `strip()` | Elimina los espacios en blanco de los extremos. |
| `replace()` | Reemplaza fragmentos de una cadena. |
| `count()` | Cuenta las apariciones de una subcadena. |
| `find()` | Busca una subcadena y devuelve su posición. |
| `split()` | Divide una cadena y genera una lista. |
| `join()` | Une elementos de una colección utilizando un separador. |

### 3. Verificación de cadenas

Se utilizan métodos para comprobar determinadas propiedades del texto:

| Método | Descripción |
|---|---|
| `startswith()` | Comprueba si una cadena comienza con un fragmento determinado. |
| `endswith()` | Comprueba si una cadena termina con un fragmento determinado. |
| `isalpha()` | Comprueba si todos los caracteres son letras. |
| `isdigit()` | Comprueba si todos los caracteres son dígitos. |
| `isalnum()` | Comprueba si todos los caracteres son letras o números. |

Se realizan comprobaciones tanto con la cadena original como después de utilizar `strip()`, para observar cómo los espacios exteriores afectan los resultados.

## Ejercicio extra: análisis de palabras

Se desarrolla un programa interactivo que permite introducir dos palabras y determinar diferentes propiedades mediante tres funciones.

### 1. Palíndromos

Una palabra es palíndroma cuando se lee igual de izquierda a derecha que de derecha a izquierda.

Se utiliza slicing inverso:

`palabra[::-1]`

Posteriormente, se compara la palabra original con su versión invertida.

### 2. Anagramas

Dos palabras son anagramas cuando contienen exactamente las mismas letras y la misma cantidad de apariciones, aunque estén organizadas de manera diferente.

Se aplican los siguientes métodos:

- `lower()`: normalizar las letras a minúsculas.
- `replace()`: eliminar espacios.
- `sorted()`: ordenar los caracteres para comparar ambas palabras.

La comparación de las listas ordenadas permite conservar las repeticiones de caracteres.

### 3. Isogramas

Una palabra es un isograma cuando no presenta letras repetidas.

Se utilizan:

- `lower()`: normalizar los caracteres.
- `set()`: obtener los caracteres únicos.
- `len()`: comparar la cantidad de caracteres originales con la cantidad de caracteres únicos.

Si ambas longitudes coinciden, no existen caracteres repetidos.

## Estructuras de control y organización

El programa adicional incorpora:

- **Funciones (`def`):** separan las comprobaciones de palíndromos, anagramas e isogramas.
- **Condicionales (`if-else`):** determinan los resultados de cada análisis.
- **Ciclo `while`:** mantiene activo el menú interactivo.
- **`match-case`:** permite seleccionar las opciones del programa.
- **`try-except`:** controla errores cuando se introduce una opción que no puede convertirse a entero.
- **`input()`:** permite recibir palabras y opciones del usuario.

## Estructura del programa

El código se organiza en dos secciones principales:

1. Operaciones fundamentales y manipulación de cadenas.
2. Ejercicio extra de análisis de palabras mediante un menú interactivo.

## Aprendizajes y conclusiones

Este reto permitió profundizar en el manejo de cadenas de caracteres y comprender que Python ofrece múltiples herramientas integradas para trabajar con texto sin necesidad de desarrollar todas las operaciones desde cero.

Uno de los conceptos más importantes fue la inmutabilidad de las cadenas: los métodos como `replace()`, `strip()` y `lower()` generan nuevas cadenas en lugar de modificar directamente la original.

También se comprendió la diferencia entre `sorted()` y `set()`. Mientras que el primero conserva las repeticiones y permite comparar la composición exacta de dos palabras, el segundo elimina los elementos duplicados y facilita detectar caracteres repetidos.

Finalmente, el ejercicio extra permitió combinar los fundamentos de Python para desarrollar un programa interactivo, utilizando funciones, estructuras de control, excepciones y diferentes estructuras de datos.

## Tecnologías utilizadas

- Python 3.10 o superior (por el uso de `match-case`).
- Funciones y métodos integrados de Python.
- Estructuras de control.
- Listas y conjuntos (`set`).

## Ejecución

Desde la terminal, ejecutar:

main.py

El programa mostrará un menú que permitirá introducir palabras para realizar los análisis o salir de la aplicación.

**Estado:** Completado.