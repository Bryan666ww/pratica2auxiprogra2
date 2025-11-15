class Empleado:
    def __init__(self, nombre, cargo, sueldo):
        self.nombre = nombre
        self.cargo = cargo
        self.sueldo = sueldo

    def __str__(self):
        return self.nombre + ", " + self.cargo + ", sueldo=" + str(self.sueldo)


class Departamento:
    def __init__(self, nombre, area):
        self.nombre = nombre
        self.area = area
        self.empleados = []

    def agregarEmpleado(self, e):
        self.empleados.append(e)

    def mostrarEmpleados(self):
        print("Departamento:", self.nombre)
        if len(self.empleados) == 0:
            print("No hay empleados")
        else:
            for emp in self.empleados:
                print("-", emp)
        print()

    def cambioSalario(self, nuevoSueldo):
        for emp in self.empleados:
            emp.sueldo = nuevoSueldo

    def pertenece(self, empleado):
        return empleado in self.empleados

    def moverEmpleadosA(self, otroDepto):
        for emp in self.empleados:
            otroDepto.agregarEmpleado(emp)
        self.empleados = []



# a) Instanciar 2 departamentos
d1 = Departamento("Sistemas", "Tecnología")
d2 = Departamento("Contabilidad", "Finanzas")

# d1 con 5 empleados
d1.agregarEmpleado(Empleado("Luis", "Programador", 3500))
d1.agregarEmpleado(Empleado("Ana", "Analista", 4000))
d1.agregarEmpleado(Empleado("Carlos", "Tester", 3200))
d1.agregarEmpleado(Empleado("Marta", "Diseñadora", 3000))
d1.agregarEmpleado(Empleado("Jorge", "Soporte", 2800))

# d2 sin empleados

print("Empleados iniciales:")
d1.mostrarEmpleados()
d2.mostrarEmpleados()

# c) cambioSalario 
d1.cambioSalario(5000)

print("Después de cambio de salario:")
d1.mostrarEmpleados()

# d)empleado de d1 pertenece a d2
print("¿Luis está en d2?", d2.pertenece(d1.empleados[0]))

# e)empleados de d1 a d2
d1.moverEmpleadosA(d2)

print("Después del traslado:")
d1.mostrarEmpleados()
d2.mostrarEmpleados()
