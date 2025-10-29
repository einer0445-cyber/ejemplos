class Persona:
    def __init__(self, nombre: str, edad: int):
        self.nombre = nombre
        self.edad = edad

    def presentacion(self):
        return f"Hola, me llamo {self.nombre} y tengo {self.edad} años."

    def cumplir_años(self):
        self.edad += 1
        return f" feliz cumpleaños, {self.nombre} ahora tienes {self.edad} años."

