class Perro:
    def __init__(self, nombre, edad):
        self.nombre = nombre
        self.edad = edad
    def Gato:
    def __init__(self, nombre, edad):
        self.nombre = nombre
        self.edad = edad
    def correr(self):
        print(f"{self.nombre} esta corriendo")

    def maullar(self):
        print(f"{self.nombre} dice: ¡miau, miau!")

    def saltar(self):
        print(f"{self.nombre} esta saltando")

    def presentarse(self):
        print(f"Hola, soy {self.nombre} y tengo {self.edad} años")

if __name__ == "__main__":
    mi_gato = Gato("Braulio", 15)
    mi_gato.presentarse()
    mi_gato.correr()
    mi_gato.maullar()
    mi_gato.saltar()