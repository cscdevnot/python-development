class Animal:

    def __init__(self, nombre, edad):

        self.nombre = nombre
        self.edad = edad

    def hacer_sonido(self):
        pass

class Perro(Animal):

    def __init__(self, nombre, edad):
        super().__init__(nombre, edad)

    def hacer_sonido(self):
        print("WOOF")

class Gato(Animal):

    def __init__(self, nombre, edad):
        super().__init__(nombre, edad)

    def hacer_sonido(self):
        print("Miauw")

class Vaca(Animal):

    def __init__(self, nombre, edad):
        super().__init__(nombre, edad)

    def hacer_sonido(self):
        print("Muuu")

def imprimir_sonidos(lista):
    
    for animal in lista:
        animal.hacer_sonido()

lista = [
    Perro("Max", 3),
    Gato("Snow", 2),
    Vaca("Lola", 2)
]

imprimir_sonidos(lista)


## Dificultad Extra

class Empleado:

    def __init__(self, identificador, nombre):

        self.identificador = identificador
        self.nombre = nombre

    def mostrar_informacion(self):

        print(f"Nombre : {self.nombre}\nIdentificador : {self.identificador}")

class Programador(Empleado):

    def __init__(self, identificador, nombre, lenguaje):
        super().__init__(identificador, nombre)
        self.lenguaje = lenguaje

    def desarrollar(self):
        print(f"{self.nombre} desarrolla en {self.lenguaje}")

class Gerente(Empleado):

    def __init__(self, identificador, nombre):
        super().__init__(identificador, nombre)
        self.empleados_a_cargo = []

    def agregar_empleado(self, empleado):
        self.empleados_a_cargo.append(empleado)

    def mostrar_empleados(self):
        for empleado in self.empleados_a_cargo:
            empleado.mostrar_informacion()

class GerenteProyecto(Gerente):

    def __init__(self, identificador, nombre, proyecto):
        super().__init__(identificador, nombre)
        self.proyecto = proyecto

    def gestionar_proyecto(self):
        print(f"{self.nombre} esta a cargo del proyecto {self.proyecto}")

gerente_general = Gerente(1, "Juan Carlos")
gerente_proyecto = GerenteProyecto(2, "Mateo", "Sistema en POO")
programador_java = Programador(3, "Mauricio", "Java")
programador_c = Programador(4, "Cristian", "C")

gerente_general.agregar_empleado(gerente_proyecto)
gerente_general.agregar_empleado(programador_java)
gerente_general.agregar_empleado(programador_c)

gerente_proyecto.agregar_empleado(programador_java)
gerente_proyecto.agregar_empleado(programador_c)

print("\nGerente General:")
gerente_general.mostrar_informacion()
print("\nSubordinados del Gerente General:")
gerente_general.mostrar_empleados()
gerente_proyecto.gestionar_proyecto()
programador_java.desarrollar()
programador_c.desarrollar()

print("\nSubGerente:")
gerente_proyecto.mostrar_informacion()
print("\nSubordinados del SubGerente:")
gerente_proyecto.mostrar_empleados()
programador_java.desarrollar()
programador_c.desarrollar()