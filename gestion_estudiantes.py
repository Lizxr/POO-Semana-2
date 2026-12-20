class Estudiante:
    def __init__(self, nombre, edad, carrera, nota):
        self.nombre = nombre
        self.edad = edad
        self.carrera = carrera
        self.nota = nota

    def mostrar_informacion(self):
        print("\n--- Información del estudiante ---")
        print(f"Nombre: {self.nombre}")
        print(f"Edad: {self.edad} años")
        print(f"Carrera: {self.carrera}")
        print(f"Nota: {self.nota}/10")

    def verificar_aprobacion(self):
        if self.nota >= 7:
            print(f"{self.nombre} está APROBADO.")
        else:
            print(f"{self.nombre} está EN PROCESO DE RECUPERACIÓN.")

    def actualizar_nota(self, nueva_nota):
        if 0 <= nueva_nota <= 10:
            self.nota = nueva_nota
            print(f"La nota de {self.nombre} se actualizó a {self.nota}/10.")
        else:
            print("Error: la nota debe estar entre 0 y 10.")


# Creación de dos objetos de la clase Estudiante
estudiante1 = Estudiante("Carlos Pérez", 19, "Tecnologías de la Información", 8.5)
estudiante2 = Estudiante("María López", 20, "Tecnologías de la Información", 6.5)

# Uso de los métodos de cada objeto
estudiante1.mostrar_informacion()
estudiante1.verificar_aprobacion()

estudiante2.mostrar_informacion()
estudiante2.verificar_aprobacion()

# Actualización de la nota del segundo estudiante
estudiante2.actualizar_nota(7.5)
estudiante2.mostrar_informacion()
estudiante2.verificar_aprobacion()
