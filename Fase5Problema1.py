# Fase 5: Clasificación de compromiso de usuarios
# Nombre del estudiante: Juan Sebastián Rojas Romero
# Grupo: 155
# Programa: Ingeniería multimedia
# Código Fuente: autoría propia

#Una matriz almacena datos de sesiones de clientes con el formato: [ID Cliente, Duración (segundos), Eventos Clics].
#Se necesita una herramienta para evaluar el nivel de compromiso de cada sesión.
#Requisitos de Desarrollo:
#Datos Iniciales: Una matriz con al menos 5 filas de datos.
#Módulos: Se requiere un módulo (función) para calcular la clasificación de compromiso de una sesión basándose en su duración y clics.
#Lógica de Negocio:
#clasificar como "Alto" (si Duración > 180s y Clics > 8).
#Clasificar como "Bajo" (si Duración < 60s o Clics < 3).
#Clasificar como "Medio" en todos los demás casos.
#Salida: Generar un informe listando el ID del cliente y su clasificación final.

def clasificar_compromiso(duracion, clics):
# se define la función para clasificar el nivel de compromiso del usuario según la duración de la sesión y el número de clics realizados.

    # Regla 1 Alto compromiso
    if duracion > 180 and clics > 8:
        return "Alto"

    # Regla 2 Bajo compromiso
    elif duracion < 60 or clics < 3:
        return "Bajo"

    # Regla 3 Todo lo demás Medio
    else:
        return "Medio"


def generar_informe(matriz_sesiones):
    
# Se define la función para generar un informe de nivel de compromiso por sesión, tomando como entrada una matriz con los datos de las sesiones de los usuarios.

    print("=" * 45)
    print("   INFORME DE NIVEL DE COMPROMISO POR SESIÓN")
    print("=" * 45)
    print(f"{'ID Cliente':<12}{'Duración(s)':<14}{'Clics':<8}{'Clasificación'}")
    print("-" * 45)

    for sesion in matriz_sesiones:
        id_cliente, duracion, clics = sesion
        clasificacion = clasificar_compromiso(duracion, clics)
        print(f"{id_cliente:<12}{duracion:<14}{clics:<8}{clasificacion}")

    print("=" * 45)
# se utiliza for para iniciar un bucle sobre cada sesión en la matriz, se extraen los datos de cada sesión y se llama a la función clasificar_compromiso para obtener 
# la clasificación correspondiente. Finalmente, se imprime el informe con los resultados.

def main():
    # Se define la función principal para ejecutar el programa, donde se inicializa una matriz de sesiones de usuarios y se llama a la función generar_informe para mostrar los resultados.

    # Datos iniciales: matriz con al menos 5 filas
    # Formato: ID Cliente, Duración (segundos), Eventos Clics
    
    matriz_sesiones = [
        ["C001", 200, 1],   # Duración alta y muchos clics = Alto
        ["C002", 45,  5],    # Duración menor a 60s = Bajo
        ["C003", 120, 6],    # No cumple ni Alto ni Bajo = Medio
        ["C004", 300, 2],    # Clics menores a 3 = Bajo
        ["C005", 190, 9],    # Duración > 180 y clics > 8 = Alto
        ["C006", 90,  4],    # Caso intermedio = Medio
    ]

    generar_informe(matriz_sesiones)
# Y finalmente se crea la matriz de sesiones con datos de ejemplo y se llama a la función generar_informe para mostrar el informe de nivel de compromiso por sesión.
main()