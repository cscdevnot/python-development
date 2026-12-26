# Reto 10 - Excepciones

## Descripción

Implementación de mecanismos de manejo de excepciones en Python para identificar, capturar y gestionar errores durante la ejecución de un programa.

El reto explora tanto las excepciones estándar de Python como la creación de excepciones personalizadas mediante herencia.

## Conceptos aprendidos

- `try`: ejecuta instrucciones que pueden generar excepciones.
- `except`: captura y gestiona excepciones.
- `else`: ejecuta instrucciones cuando no ocurre ninguna excepción.
- `finally`: ejecuta instrucciones independientemente del resultado.
- `raise`: permite lanzar excepciones manualmente.
- `Exception`: clase base para crear excepciones personalizadas.
- `isinstance()`: permite comprobar el tipo de un objeto.
- `type()`: permite identificar el tipo de un objeto.

## Implementación

### 1. Manejo básico de excepciones

Se realizaron operaciones que generan errores intencionales, como dividir entre cero y acceder a índices inexistentes de una lista.

Se utilizaron bloques `try`, `except`, `else` y `finally` para controlar su ejecución.

### 2. Identificación de excepciones

Se utilizaron excepciones estándar para identificar diferentes situaciones:

- `ZeroDivisionError`: división entre cero.
- `IndexError`: acceso a un índice inexistente.
- `TypeError`: operación con tipos incompatibles.
- `ValueError`: valor no permitido.

También se utilizó `type(error).__name__` para identificar el tipo de excepción y `str(error)` para obtener su mensaje.

### 3. Excepciones personalizadas

Se creó la clase `ValorZero`, heredando de `Exception`, para representar una condición específica dentro de la validación de datos.

Se implementó la función `procesar_datos(valor)`, encargada de validar los datos y lanzar excepciones según las condiciones establecidas.

Se utilizaron excepciones estándar y personalizadas:

- `ValueError`: valores negativos y decimales.
- `TypeError`: cadenas de texto.
- `ValorZero`: valor igual a cero.

Finalmente, las excepciones fueron capturadas desde fuera de la función, separando la validación de datos de la gestión de errores.

## Aprendizajes

El manejo de excepciones permite desarrollar programas más robustos, controlar situaciones inesperadas y evitar interrupciones no gestionadas durante la ejecución.

También se comprendió la importancia de separar responsabilidades, permitiendo que las funciones se encarguen de procesar y validar información mientras que el programa principal decide cómo gestionar los errores.

## Estado

**RETO COMPLETADO**