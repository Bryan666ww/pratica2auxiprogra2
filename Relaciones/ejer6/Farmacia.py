class ProductoFarmaceutico:
    def __init__(self, nombre, fabricante):
        self.nombre = nombre
        self.fabricante = fabricante

    def getNombre(self):
        return self.nombre

    def getFabricante(self):
        return self.fabricante


class Registro:
    def __init__(self, codigo, fecha):
        self.codigo = codigo
        self.fecha = fecha

    def getCodigo(self):
        return self.codigo

    def getFecha(self):
        return self.fecha


class Medicamento(ProductoFarmaceutico):
    def __init__(self, nombre, fabricante, dosis, via, registro):
        super().__init__(nombre, fabricante)
        self.dosis = dosis
        self.via = via
        self.registro = registro  

    def getDosis(self):
        return self.dosis

    def getVia(self):
        return self.via

    def getRegistro(self):
        return self.registro


class Suplemento(ProductoFarmaceutico):
    def __init__(self, nombre, fabricante, tipo, cantidad):
        super().__init__(nombre, fabricante)
        self.tipo = tipo
        self.cantidad = cantidad

    def getTipo(self):
        return self.tipo

    def getCantidad(self):
        return self.cantidad


class Farmacia:
    def __init__(self, direccion, encargado):
        self.direccion = direccion
        self.encargado = encargado
        self.medicamentos = []  

    def agregarMedicamento(self, med):
        self.medicamentos.append(med)

    def mostrarMedicamentos(self):
        print("Farmacia:", self.direccion, "-", self.encargado)
        if len(self.medicamentos) == 0:
            print("No hay medicamentos")
        else:
            for m in self.medicamentos:
                if isinstance(m, Medicamento):
                    reg = m.getRegistro()
                    print("Medicamento:", m.getNombre(), ", fabricante:", m.getFabricante(), ", dosis:", m.getDosis(), ", via:", m.getVia(), ", registro:", reg.getCodigo(), reg.getFecha())
                elif isinstance(m, Suplemento):
                    print("Suplemento:", m.getNombre(), ", fabricante:", m.getFabricante(), ", tipo:", m.getTipo(), ", cantidad:", m.getCantidad())
        print()
reg1 = Registro("REG-001", "2025-11-14")
med1 = Medicamento("Ibuprofeno", "Bagó", "400mg", "oral", reg1)
sup1 = Suplemento("Vitamina C", "Laboratorios X", "Vitamina", 100)

farm = Farmacia("Av. 6 de Agosto 1234", "María López")

farm.agregarMedicamento(med1)
farm.agregarMedicamento(sup1)

farm.mostrarMedicamentos()
