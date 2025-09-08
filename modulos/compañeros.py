def obtener_compañeros(cant_compañeros):
    compañeros = []
    for i in range(cant_compañeros):
        nombre = input(f"Introduce el nombre del compañero: ")
        edad = int(input("Por favor, introduce tu edad: "))
        compañeros.append((nombre, edad))
    compañeros.sort(key=lambda x: x[1])
    return compañeros

# compañeros = obtener_compañeros(3)

# print (compañeros)\\@@