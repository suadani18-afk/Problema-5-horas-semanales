# Programa: cálculo y clasificación de horas semanales
# Problema 5 - Fase 5 - Fundamentos de Programación

# Matriz: [nombre, lunes, martes, miercoles, jueves, viernes]
recursos = [
    ["Ana", 8, 8, 8, 8, 8],
    ["Carlos", 9, 9, 8, 9, 8],
    ["Luisa", 7, 8, 8, 7, 8],
    ["Pedro", 8, 8, 9, 8, 9]
]

def calcular_jornada(recurso):
    """Calcula el total semanal y clasifica la jornada."""
    total_horas = sum(recurso[1:6])

    if total_horas > 40:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario estandar"

    return total_horas, clasificacion


print("INFORME DE HORAS TRABAJADAS")
print("-----------------------------------------------")
print("{:<12} {:<15} {}".format("Recurso", "Total horas", "Clasificacion"))
print("-----------------------------------------------")

for recurso in recursos:
    total, jornada = calcular_jornada(recurso)
    print("{:<12} {:<15} {}".format(recurso[0], total, jornada))

print("-----------------------------------------------")
