class Facultad:
    def __init__(self, nombre, sigla):
        self.nombre = nombre
        self.sigla = sigla
        self.bailarines = []

    def agregarBailarin(self, b):
        self.bailarines.append(b)

    def listarBailarines(self):
        for b in self.bailarines:
            print(b.nombre, b.edad, b.ci)


class Fraternidad:
    def __init__(self, nombre, tipo, encargado):
        self.nombre = nombre
        self.tipo = tipo
        self.encargado = encargado
        self.bailarines = []

    def agregarBailarin(self, b):
        self.bailarines.append(b)

    def listarBailarines(self):
        for b in self.bailarines:
            print(b.nombre, b.edad, b.ci)

    def getEncargado(self):
        return self.encargado


class Bailarin:
    def __init__(self, nombre, edad, ci, facultad, fraternidad):
        self.nombre = nombre
        self.edad = edad
        self.ci = ci
        self.facultad = facultad
        self.fraternidad = fraternidad

    def mostrar(self):
        print(self.nombre, self.edad, self.ci, 
              self.facultad.nombre, 
              self.fraternidad.nombre)


class SistemaEntradas:
    def __init__(self):
        self.facultades = []
        self.fraternidades = []
        self.bailarines = []

    def verificarDuplicado(self, ci):
        for b in self.bailarines:
            if b.ci == ci:
                return True
        return False

    def registrarBailarin(self, nombre, edad, ci, facultad, fraternidad):
        if self.verificarDuplicado(ci):
            print("Error, el bailarín ya pertenece a una fraternidad")
            return

        b = Bailarin(nombre, edad, ci, facultad, fraternidad)
        self.bailarines.append(b)
        facultad.agregarBailarin(b)
        fraternidad.agregarBailarin(b)

    def listarTodo(self):
        for b in self.bailarines:
            b.mostrar()


# -----------------------------------
# INSTANCIAS (5 bailarines, 2 frats, 2 facus)
# -----------------------------------

s = SistemaEntradas()

f1 = Facultad("Ingeniería", "FI")
f2 = Facultad("Derecho", "FD")

fr1_enc = Bailarin("Marco", 30, 9001, f1, None)
fr2_enc = Bailarin("Ana", 27, 9002, f2, None)

fr1 = Fraternidad("Caporales San Simón", "Caporal", fr1_enc)
fr2 = Fraternidad("Tobas UMSA", "Toba", fr2_enc)

s.facultades.extend([f1, f2])
s.fraternidades.extend([fr1, fr2])

s.registrarBailarin("Luis", 20, 1001, f1, fr1)
s.registrarBailarin("Sofia", 21, 1002, f2, fr1)
s.registrarBailarin("Carlos", 22, 1003, f1, fr2)
s.registrarBailarin("María", 19, 1004, f2, fr2)
s.registrarBailarin("Jose", 23, 1005, f1, fr1)

s.listarTodo()
