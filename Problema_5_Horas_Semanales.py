# Nombre: Cristian Camilo Sanchez Ruiz
# Curso: Fundamentos de Programacion
# Programa: Ingenieria de Sistemas
# Problema 5: Horas semanales empleados

# Lista de los dias laborales
DIAS = ["Lunes", "Martes", "Miercoles", "Jueves", "Viernes"]

# Matriz para almacenar los datos de los 4 recursos
# Cada fila contiene el nombre y las horas de lunes a viernes
matriz = []

# Ingreso de la informacion de los recursos
for i in range(4):
    print(f"\n--- RECURSO {i + 1} ---")

    nombre = input("Ingrese el nombre del recurso: ")

    # Crear una fila con el nombre del recurso
    fila = [nombre]

    # Ingresar las horas trabajadas cada dia
    for dia in DIAS:
        while True:
            try:
                horas = float(input(f"Horas trabajadas el {dia}: "))

                if horas >= 0:
                    fila.append(horas)
                    break
                else:
                    print("Error: las horas no pueden ser negativas.")

            except ValueError:
                print("Error: ingrese un valor numerico.")

    # Agregar la fila completa a la matriz
    matriz.append(fila)


# Funcion para calcular y clasificar la jornada laboral
def calcular_jornada(matriz):
    """
    Calcula el total de horas semanales de cada recurso
    y clasifica su jornada laboral.

    Si supera las 40 horas, se clasifica como Sobretiempo.
    En caso contrario, se clasifica como Horario estandar.
    """

    # Recorrer cada recurso de la matriz
    for recurso in matriz:

        # Obtener el nombre del recurso
        nombre = recurso[0]

        # Obtener las horas de lunes a viernes
        horas_semana = recurso[1:]

        # Calcular la suma total de horas
        total_horas = sum(horas_semana)

        # Clasificar la jornada laboral
        if total_horas > 40:
            clasificacion = "Sobretiempo"
        else:
            clasificacion = "Horario estandar"

        # Mostrar los resultados
        print("\n------------------------------")
        print(f"Recurso: {nombre}")
        print(f"Total de horas semanales: {total_horas}")
        print(f"Clasificacion: {clasificacion}")


# Mostrar los resultados finales
print("\n=== REPORTE DE HORAS SEMANALES ===")

# Llamar a la funcion
calcular_jornada(matriz)