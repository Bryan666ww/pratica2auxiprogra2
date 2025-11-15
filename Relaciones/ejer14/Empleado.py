class Empleado:
    def __init__(self, nombre, puesto, salario):
        self.nombre = nombre
        self.puesto = puesto
        self.salario = salario

class Empresa:
    def __init__(self, nombre):
        self.nombre = nombre
        self.empleados = []
    
    def agregar_empleado(self, empleado):
        self.empleados.append(empleado)
        print("Empleado " + empleado.nombre + " agregado a " + self.nombre)
    
    def mostrar_empresa(self):
        print("Empresa: " + self.nombre)
        print("Empleados:")
        for empleado in self.empleados:
            print("- " + empleado.nombre + " | " + empleado.puesto + " | $" + str(empleado.salario))
    
    def buscar_empleado(self, nombre):
        for empleado in self.empleados:
            if empleado.nombre == nombre:
                return empleado
        return None
    
    def eliminar_empleado(self, nombre):
        for empleado in self.empleados:
            if empleado.nombre == nombre:
                self.empleados.remove(empleado)
                print("Empleado " + nombre + " eliminado")
                return True
        print("Empleado " + nombre + " no encontrado")
        return False
    
    def promedio_salarial(self):
        if not self.empleados:
            return 0
        total = sum(empleado.salario for empleado in self.empleados)
        return total / len(self.empleados)
    
    def empleados_salario_mayor(self, valor):
        resultado = []
        for empleado in self.empleados:
            if empleado.salario > valor:
                resultado.append(empleado)
        return resultado

# a) Crear una empresa y agregar varios empleados
empresa = Empresa("Tech Solutions")

empleado1 = Empleado("Juan Perez", "Desarrollador", 3000)
empleado2 = Empleado("Maria Garcia", "Diseñadora", 2500)
empleado3 = Empleado("Carlos Lopez", "Gerente", 5000)
empleado4 = Empleado("Ana Martinez", "Analista", 3500)

empresa.agregar_empleado(empleado1)
empresa.agregar_empleado(empleado2)
empresa.agregar_empleado(empleado3)
empresa.agregar_empleado(empleado4)

print()
# b) Mostrar la información de la empresa y sus empleados
empresa.mostrar_empresa()

print()
# c) Buscar un empleado por nombre
empleado_buscado = empresa.buscar_empleado("Maria Garcia")
if empleado_buscado:
    print("Empleado encontrado: " + empleado_buscado.nombre + " - " + empleado_buscado.puesto + " - $" + str(empleado_buscado.salario))
else:
    print("Empleado no encontrado")

print()
# d) Eliminar un empleado por nombre
empresa.eliminar_empleado("Carlos Lopez")

print()
# Mostrar empresa después de eliminar
empresa.mostrar_empresa()

print()
# e) Calcular y mostrar promedio salarial
promedio = empresa.promedio_salarial()
print("Promedio salarial: $" + str(promedio))

print()
# Listar empleados con salario mayor a un valor
valor = 3000
empleados_mayores = empresa.empleados_salario_mayor(valor)
print("Empleados con salario mayor a $" + str(valor) + ":")
for emp in empleados_mayores:
    print("- " + emp.nombre + ": $" + str(emp.salario))