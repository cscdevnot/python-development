
# Reto 06 — Recursividad

## 1. Conceptos aprendidos

- Recursividad: una función que se llama a sí misma.
- Caso base: condición que detiene las llamadas recursivas.
- Caso recursivo: parte donde la función vuelve a llamarse.
- Pila de llamadas (Call Stack): mecanismo que administra las llamadas de funciones.

## 2. Ejercicio 1 — Cuenta regresiva

**Objetivo:** Imprimir números desde 100 hasta 0 utilizando recursividad.

**Aprendizaje:** Comprendí cómo modificar el parámetro en cada llamada y establecer una condición de terminación.

## 3. Ejercicio 2 — Factorial

**Objetivo:** Calcular el factorial de un número mediante recursividad.

**Fórmula:**

n! = n * (n-1)!

**Caso base:**

0! = 1

**Aprendizaje:** Comprendí cómo utilizar return para recuperar los resultados de las llamadas anteriores.

## 4. Ejercicio 3 — Fibonacci

**Objetivo:** Obtener el elemento de una posición específica de Fibonacci.

**Fórmula:**

F(n) = F(n-1) + F(n-2)

**Casos base:**

F(0) = 0
F(1) = 1

**Aprendizaje:** Comprendí cómo implementar recursividad múltiple y detecté que pueden existir cálculos repetidos.

## 5. Conclusiones

La recursividad permite resolver problemas dividiéndolos en problemas más pequeños.

Es importante definir correctamente los casos base para evitar llamadas infinitas.

También aprendí que una implementación recursiva puede ser correcta, pero no necesariamente eficiente.

## Ejecución

python main.py


**COMPLETADO**