# Reto 09 - Herencia y Polimorfismo

## Descripción

Este reto tiene como objetivo comprender y aplicar los conceptos de **herencia y polimorfismo** mediante dos ejercicios prácticos en Python.

El ejercicio principal consiste en desarrollar una jerarquía de animales donde diferentes clases heredan atributos y métodos de una clase base, implementando su propio comportamiento.

La dificultad extra consiste en desarrollar un sistema de gestión de empleados para practicar la herencia multinivel y las relaciones entre objetos.

## Ejercicio principal: Sonidos de animales

### Objetivo

Crear una clase base llamada `Animal` y tres clases derivadas: `Perro`, `Gato` y `Vaca`.

Cada subclase hereda los atributos comunes de `Animal` y sobrescribe el método `hacer_sonido()` para producir un sonido característico.

### Clases implementadas

- **Animal:** Clase base que contiene los atributos `nombre` y `edad`.
- **Perro:** Hereda de `Animal` e implementa su propio sonido.
- **Gato:** Hereda de `Animal` e implementa su propio sonido.
- **Vaca:** Hereda de `Animal` e implementa su propio sonido.

### Funcionamiento

Se implementa una función llamada `imprimir_sonidos()` que recibe una lista de animales y recorre sus elementos para ejecutar el método `hacer_sonido()` de cada objeto.

Esto demuestra el polimorfismo, ya que una misma llamada a un método produce diferentes resultados dependiendo de la clase del objeto.

## Dificultad extra: Sistema de gestión de empleados

### Objetivo

Desarrollar un sistema sencillo de gestión empresarial utilizando herencia y relaciones entre objetos.

### Clases implementadas

- **Empleado:** Clase base que contiene los atributos `identificador` y `nombre`, además de un método para mostrar información general.
- **Programador:** Hereda de `Empleado`, incorpora el atributo `lenguaje` y un método para representar el desarrollo de software.
- **Gerente:** Hereda de `Empleado` y mantiene una lista de empleados a su cargo.
- **GerenteProyecto:** Hereda de `Gerente`, incorpora el atributo `proyecto` y un método para gestionar el proyecto.

### Funcionamiento

Se simula una estructura empresarial compuesta por:

- Un gerente general.
- Un gerente de proyecto.
- Dos programadores.

El gerente general tiene a su cargo al gerente de proyecto y a los dos programadores. Por su parte, el gerente de proyecto supervisa únicamente a los dos programadores.

Ambos gerentes mantienen sus propias listas de empleados, aunque pueden almacenar referencias a los mismos objetos.

## Conceptos practicados

- Programación Orientada a Objetos (POO).
- Clases y objetos.
- Herencia.
- Herencia multinivel.
- Sobrescritura de métodos.
- Polimorfismo.
- Función `super()`.
- Atributos de instancia.
- Relaciones entre objetos.
- Listas de objetos.
- Reutilización de código.
- Separación de responsabilidades.

## Aprendizajes

A través de este reto se comprendió cómo la herencia permite reutilizar atributos y métodos de clases superiores, mientras que el polimorfismo permite que diferentes objetos respondan de manera distinta a una misma llamada de método.

También se practicaron las relaciones entre objetos, comprendiendo cómo una clase puede mantener referencias a instancias de otras clases sin necesidad de establecer una relación de herencia.

## Tecnologías utilizadas

- Python 3.
- Biblioteca estándar de Python.

## Estado del reto

**Completado**