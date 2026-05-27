# Programa para calcular las horas trabajadas por un equipo durante la semana
# Nombre: Juan Esteban Aguirre Castro
# Grupo: 213022_165
# Programa: Ingeniería de Sistemas
# Código fuente: autoría propia

# Matriz donde se guarda el nombre de cada persona
# y las horas trabajadas de lunes a viernes
DATOS_RECURSOS = [
    ["Sofia", 8, 8, 7, 9, 8],
    ["Julian", 9, 8, 9, 8, 9],
    ["Claudia", 7, 7, 8, 7, 8],
    ["Elisa", 10, 9, 8, 9, 10]
]

# Límite de horas para considerar sobretiempo
UMBRAL_HORAS = 40


# Función para calcular las horas semanales
# y clasificar la jornada laboral
def calcular_jornada(recurso):

    # Guardar el nombre de la persona
    nombre = recurso[0]

    # Tomar solamente las horas trabajadas
    # dejando por fuera el nombre
    horas = recurso[1:]

    # Sumar todas las horas de la semana
    total_horas = sum(horas)

    # Verificar si trabajó más de 40 horas
    if total_horas > UMBRAL_HORAS:

        # Si supera las 40 horas
        # se clasifica como sobretiempo
        clasificacion = "Sobretiempo"

    else:

        # Si no supera las 40 horas
        # se clasifica como horario estándar
        clasificacion = "Horario Estándar"

    # Retornar los resultados
    return nombre, total_horas, clasificacion


# Título del programa
print("INFORME DE HORAS SEMANALES\n")


# Recorrer la matriz de recursos
for recurso in DATOS_RECURSOS:

    # Llamar la función para calcular resultados
    nombre, total_horas, clasificacion = calcular_jornada(recurso)

    # Mostrar resultados de cada persona
    print("Nombre:", nombre)
    print("Total de horas:", total_horas)
    print("Clasificación:", clasificacion)

    # Línea separadora
    print("-----------------------------")