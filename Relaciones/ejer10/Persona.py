class Persona:
    def __init__(self, nombre, apellido, edad, ci):
        self.nombre = nombre
        self.apellido = apellido
        self.edad = edad
        self.ci = ci

class Speaker(Persona):
    def __init__(self, nombre, apellido, edad, ci, especialidad):
        super().__init__(nombre, apellido, edad, ci)
        self.especialidad = especialidad

class Participante(Persona):
    def __init__(self, nombre, apellido, edad, ci, noTicket):
        super().__init__(nombre, apellido, edad, ci)
        self.noTicket = noTicket

class Charta:
    def __init__(self, lugar, nombreCharta, speaker):
        self.lugar = lugar
        self.nombreCharta = nombreCharta
        self.S = speaker
        self.np = 0
        self.P = []
    
    def agregar_participante(self, participante):
        if self.np < 50:
            self.P.append(participante)
            self.np += 1
            return True
        return False
    
    def eliminar_charta(self):
        self.S = None
        self.P = []
        self.np = 0

class Evento:
    def __init__(self, nombre):
        self.nombre = nombre
        self.nc = 0
        self.C = []
    
    def agregar_charta(self, charta):
        if self.nc < 50:
            self.C.append(charta)
            self.nc += 1
            return True
        return False
    
    def edad_promedio_participantes(self):
        if self.nc == 0:
            return 0
        
        total_edad = 0
        total_participantes = 0
        
        for charta in self.C:
            for participante in charta.P:
                total_edad += participante.edad
                total_participantes += 1
        
        if total_participantes == 0:
            return 0
        return total_edad / total_participantes
    
    def buscar_persona(self, nombre, apellido):
        for charta in self.C:
        
            if charta.S and charta.S.nombre == nombre and charta.S.apellido == apellido:
                return charta.S, "Speaker"
            
            for participante in charta.P:
                if participante.nombre == nombre and participante.apellido == apellido:
                    return participante, "Participante"
        
        return None, "No encontrado"
    
    def eliminar_chartas_speaker(self, ci):
        chartas_eliminadas = []
        chartas_restantes = []
        
        for charta in self.C:
            if charta.S and charta.S.ci == ci:
                chartas_eliminadas.append(charta)
            else:
                chartas_restantes.append(charta)
        
        self.C = chartas_restantes
        self.nc = len(self.C)
        return chartas_eliminadas
    
    def ordenar_chartas_participantes(self):
        self.C.sort(key=lambda charta: charta.np, reverse=True)
    
    def mostrar_evento(self):
        print("Evento: " + self.nombre)
        print("Chartas: " + str(self.nc))
        for i, charta in enumerate(self.C, 1):
            print(str(i) + ". " + charta.nombreCharta + " - Lugar: " + charta.lugar + " - Participantes: " + str(charta.np))
            if charta.S:
                print("   Speaker: " + charta.S.nombre + " " + charta.S.apellido)

speaker1 = Speaker("Carlos", "Mendez", 35, 123456, "Tecnologia")
speaker2 = Speaker("Ana", "Garcia", 28, 789012, "Ciencia")
speaker3 = Speaker("Luis", "Torres", 40, 345678, "Educacion")

participante1 = Participante("Juan", "Perez", 20, 111111, 1)
participante2 = Participante("Maria", "Lopez", 22, 222222, 2)
participante3 = Participante("Pedro", "Sanchez", 25, 333333, 3)
participante4 = Participante("Laura", "Diaz", 19, 444444, 4)
participante5 = Participante("Carlos", "Mendez", 35, 123456, 5)  # Mismo que speaker

charta1 = Charta("Auditorio A", "Inteligencia Artificial", speaker1)
charta2 = Charta("Sala B", "Robotica Avanzada", speaker2)
charta3 = Charta("Sala C", "Innovacion Educativa", speaker3)

charta1.agregar_participante(participante1)
charta1.agregar_participante(participante2)
charta1.agregar_participante(participante5) 

charta2.agregar_participante(participante3)
charta2.agregar_participante(participante4)

charta3.agregar_participante(participante1)


evento = Evento("Congreso de Tecnologia 2024")
evento.agregar_charta(charta1)
evento.agregar_charta(charta2)
evento.agregar_charta(charta3)

print("EVENTO INICIAL:")
evento.mostrar_evento()

print("\n" + "="*50)

promedio = evento.edad_promedio_participantes()
print("Edad promedio de participantes: " + str(promedio))

print()


persona, rol = evento.buscar_persona("Carlos", "Mendez")
if persona:
    print("Persona encontrada: " + persona.nombre + " " + persona.apellido + " como " + rol)
else:
    print("Persona no encontrada")

print()

print("Eliminando chartas del speaker CI 789012...")
chartas_eliminadas = evento.eliminar_chartas_speaker(789012)
print("Chartas eliminadas: " + str(len(chartas_eliminadas)))

print()

print("Ordenando chartas por participantes...")
evento.ordenar_chartas_participantes()

print("EVENTO FINAL:")
evento.mostrar_evento()