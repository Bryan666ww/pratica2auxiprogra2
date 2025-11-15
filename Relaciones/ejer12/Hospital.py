class Doctor:
    def __init__(self, nombre, especialidad):
        self.nombre = nombre
        self.especialidad = especialidad

class Hospital:
    def __init__(self, nombre):
        self.nombre = nombre
        self.doctores = []
    
    def asignar_doctor(self, doctor):
        self.doctores.append(doctor)
        print("Doctor " + doctor.nombre + " asignado a " + self.nombre)
    
    def mostrar_doctores(self):
        print("Doctores del hospital " + self.nombre + ":")
        for doctor in self.doctores:
            print("- " + doctor.nombre + " (" + doctor.especialidad + ")")


doctor1 = Doctor("Carlos Mendez", "Cardiologo")
doctor2 = Doctor("Ana Garcia", "Pediatra")
doctor3 = Doctor("Luis Torres", "Cirujano")


hospital1 = Hospital("Hospital Central")
hospital2 = Hospital("Clinica Norte")


hospital1.asignar_doctor(doctor1)
hospital1.asignar_doctor(doctor2)

hospital2.asignar_doctor(doctor1)  
hospital2.asignar_doctor(doctor3)

print()
hospital1.mostrar_doctores()
print()
hospital2.mostrar_doctores()    