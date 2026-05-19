#Matriz de videoteca 
#[Titulo, año, calificacion, genero]

videoteca = [
    ["Oppenheimer", 2023, 9, "Drama"],
    ["barbie", 2023, 7, "Comedia"],
    ["Top Gun: Maverick", 2022, 8, "Acción"],
    ["Spider-Man: No Way Home", 2021, 9, "Acción"],
    ["Tom y Jerry", 2021, 6, "Animación"],
    ["El Rey León", 2019, 8, "Animación"],
    ["Escuadrón Suicida", 2016, 6, "Acción"],
    ]
#funcion para contar titulos que cumplen las criticas 

def contar_titulos(matriz, calificacion_minima, año_limite):
    contador = 0
    for titulo in matriz:
        año = titulo[1]
        calificacion = titulo[2]

        #verificar ambas condiciones
        if calificacion >= calificacion_minima and año >= año_limite:
            contador += 1
    return contador

#Ejemplo de uso
umbral_calificacion = 9
año_limite = 2021

#Llamado de la funcion 
resultado = contar_titulos(videoteca, umbral_calificacion, año_limite)

#Mostrar el resultado
print(f"Cantidad de títulos con calificación >= {umbral_calificacion} y año >= {año_limite}: {resultado}")
