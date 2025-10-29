class Empleado:
    def __init__(self, nombre, salario):
        self.__nombre = nombre
        self.__salario = salario

    def mostrar_nombre(self):
        return self.__nombre


    def aumentar_salario(self, porcentaje):
        if porcentaje > 0:
            aumento = self.__salario * (porcentaje / 100)
            self.__salario += aumento
        else:
            print("El porcentaje debe ser positivo.")

    def mostrar_salario(self):
        return self.__salario


empleado1 = Empleado("Jaiver", 2000000)

print("Nombre del empleado:", empleado1.mostrar_nombre())
print("Salario actual:", empleado1.mostrar_salario())

empleado1.aumentar_salario(10) 
print("Salario después del aumento:", empleado1.mostrar_salario())
