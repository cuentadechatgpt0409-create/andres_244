# Fase 5 - Evaluación Final POA
# Estudiante: Andrés Felipe Ortega Barón
# Grupo: 213022_430
# Problema 4 - Videoteca digital

# Matriz con datos de ejemplo: título, año, calificación y género.
peliculas = [
    ["Horizonte", 2023, 9.0, "Ciencia ficción"],
    ["El último viaje", 2018, 9.0, "Aventura"],
    ["La montaña", 2024, 7.0, "Drama"],
    ["Voces del bosque", 2020, 8.0, "Suspenso"],
    ["Camino al futuro", 2021, 8.5, "Ciencia ficción"],
    ["Una nueva historia", 2019, 7.5, "Comedia"],
    ["Luz de medianoche", 2022, 7.9, "Misterio"]
]

# Criterios para seleccionar las películas.
calificacion_minima = 8.0
anio_limite = 2020

# Función que cuenta las películas que cumplen las dos condiciones.
def contar_peliculas(matriz, calificacion_minima, anio_limite):
    contador = 0

    for pelicula in matriz:
        anio = pelicula[1]
        calificacion = pelicula[2]

        if calificacion >= calificacion_minima and anio >= anio_limite:
            contador += 1

    return contador


# Ejecución del programa.
def main():
    total = contar_peliculas(peliculas, calificacion_minima, anio_limite)

    print("=== VIDEOTECA DIGITAL ===")
    print("Calificación mínima:", calificacion_minima)
    print("Año límite:", anio_limite)
    print("Total de películas que cumplen los criterios:", total)


if __name__ == "__main__":
    main()
