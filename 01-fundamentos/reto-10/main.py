## Manejo de Excepciones

numero = 10
numeros = [1, 2, 3]

try:
    resultado = numero / 0
except Exception as error:
    tipo_error = type(error).__name__
    mensaje_error = str(error)

    print(f"Tipo de error : {tipo_error}")
    print(f"Detalle : {mensaje_error}")
else:
    print(resultado)
finally:
    print("Captura de error finalizada.")

print("\n")

try:
    indice = numeros[5]
except Exception as error:
    tipo_error = type(error).__name__
    mensaje_error = str(error)

    print(f"Tipo de error : {tipo_error}")
    print(f"Detalle : {mensaje_error}")
else:
    print(indice)
finally:
    print("Captura de error finalizada.")

print("\n")

class ValorZero(Exception):
    pass

def procesar_datos(valor):

    if isinstance(valor, int):
        if valor < 0:
            raise ValueError("El valor ingresado no puede ser negativo")
        
        if valor == 0:
            raise ValorZero("EL valor ingresado debe ser mayor que 0.")

    if isinstance(valor, float):
        raise ValueError("El valor ingresado no puede contener decimales.")

    if isinstance(valor, str):
        raise TypeError("El valor ingresado no puede ser texto.")
        

try:
    procesar_datos(10)
except ValueError as e:
    print(e)
except TypeError as e:
    print(e)
except ValorZero as e:
    print(e)
else:
    print("Valor ingresado correctamente.")
finally:
    print("Procesamiento de datos completado.")