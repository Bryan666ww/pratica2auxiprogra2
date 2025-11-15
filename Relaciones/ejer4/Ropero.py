class Ropa:
    def __init__(self, tipo, material):
        self.tipo = tipo
        self.material = material

    def __str__(self):
        return self.tipo + ", material=" + self.material


class Ropero:
    def __init__(self, material):
        self.material = material
        self.ropas = []
        self.nroRopas = 0

    def agregarRopa(self, r):
        if self.nroRopas < 20:
            self.ropas.append(r)
            self.nroRopas += 1
        else:
            print("El ropero ya está lleno ")

    def eliminarPorMaterial(self, mat):
        nuevaLista = []
        for prenda in self.ropas:
            if prenda.material != mat:
                nuevaLista.append(prenda)
        self.ropas = nuevaLista
        self.nroRopas = len(self.ropas)

    def eliminarPorTipo(self, tipo):
        nuevaLista = []
        for prenda in self.ropas:
            if prenda.tipo != tipo:
                nuevaLista.append(prenda)
        self.ropas = nuevaLista
        self.nroRopas = len(self.ropas)

    def mostrarPorMaterial(self, mat):
        print("Prendas de material", mat)
        for prenda in self.ropas:
            if prenda.material == mat:
                print("-", prenda)
        print()

    def mostrarPorTipo(self, tipo):
        print("Prendas de tipo", tipo)
        for prenda in self.ropas:
            if prenda.tipo == tipo:
                print("-", prenda)
        print()


rop = Ropero("Madera")

# b) N prendas
rop.agregarRopa(Ropa("Camisa", "Algodón"))
rop.agregarRopa(Ropa("Pantalón", "Jean"))
rop.agregarRopa(Ropa("Chaqueta", "Cuero"))
rop.agregarRopa(Ropa("Polera", "Algodón"))
rop.agregarRopa(Ropa("Medias", "Lana"))

# c) Eliminar
rop.eliminarPorMaterial("Cuero")   
rop.eliminarPorTipo("Medias")      

# d) 
rop.mostrarPorMaterial("Algodón")
rop.mostrarPorTipo("Pantalón")
