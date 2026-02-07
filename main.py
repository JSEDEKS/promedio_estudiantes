# Programa 1: Promedio de estudiantes con asignaturas específicas

estudiantes = 4
asignaturas = ["Español", "Matemáticas", "Ciencias"]

calificaciones = []

print("Ingrese las calificaciones de los estudiantes:")

for i in range(estudiantes):
    fila = []
    print(f"\nEstudiante {i + 1}:")
    for asignatura in asignaturas:
        while True:
            try:
                nota = float(input(f"  {asignatura}: "))
                if nota < 0 or nota > 100:
                    print("  Error: la calificación debe estar entre 0 y 100.")
                else:
                    fila.append(nota)
                    break
            except ValueError:
                print("  Error: debe ingresar un número válido.")
    calificaciones.append(fila)

# Promedio por estudiante
print("\nPromedio de cada estudiante:")
for i in range(estudiantes):
    promedio = sum(calificaciones[i]) / len(asignaturas)
    print(f"Estudiante {i + 1}: {promedio:.2f}")

# Promedio por asignatura
print("\nPromedio de cada asignatura:")
for j in range(len(asignaturas)):
    suma = 0
    for i in range(estudiantes):
        suma += calificaciones[i][j]
    promedio = suma / estudiantes
    print(f"{asignaturas[j]}: {promedio:.2f}")
