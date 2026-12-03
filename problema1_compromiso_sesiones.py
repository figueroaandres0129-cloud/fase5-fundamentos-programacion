
# Nombre del estudiante: Andrés Fabian Figueroa Moreno
# Grupo: 213022_414
# Programa: Ingeniería de Sistemas
# Curso: Fundamentos de Programación
# Código fuente: autoría propia

# Matriz con información de las sesiones de los clientes
# Formato: [ID del cliente, duración en segundos, número de clics]

sesiones = [
    [101, 240, 12],
    [102, 45, 5],
    [103, 120, 4],
    [104, 200, 6],
    [105, 180, 8]
]


# Función que clasifica el nivel de compromiso de una sesión
def clasificar_compromiso(duracion, clics):

    if duracion > 180 and clics > 8:
        return "Alto"

    elif duracion < 60 or clics < 3:
        return "Bajo"

    else:
        return "Medio"


# Programa principal
print("______________________________________")
print(" CLASIFICACIÓN DE SESIONES DE CLIENTES")
print("______________________________________")

print("ID del cliente\tNivel de compromiso")
print("______________________________________")

# Recorrer la matriz y clasificar cada sesión
for sesion in sesiones:

    id_cliente = sesion[0]
    duracion = sesion[1]
    clics = sesion[2]

    nivel = clasificar_compromiso(duracion, clics)

    print(f"{id_cliente}\t\t{nivel}")

print("--------------------------------------")
print("Proceso finalizado.")
