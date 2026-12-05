# Recursividad
contador = 100

def decremento_hasta_0(contador):

    if contador == 0:
        print(contador)
        return

    print(contador)
    decremento_hasta_0(contador - 1)

decremento_hasta_0(contador)

# Dificultad extra

#Factorial
numero = 5

def factorial(numero):

    if numero == 1:
        return numero

    else:
        return (numero * factorial(numero - 1))

resultado = factorial(numero)
print(f"Factorial: {resultado}")

# Fibonacci
numero_2 = 10

def fibonacci(numero):

    if numero == 1:
        return 1
    elif numero == 0:
        return 0
    else:
        return (fibonacci(numero - 1) + fibonacci(numero - 2))

resultado_2 = fibonacci(numero_2)
print(f"Fibonacci: {resultado_2}")