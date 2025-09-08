animales = ['perro', 'gato', 'conejo', 'loro']

# for animal in animales:
#     print(f'El animal es: {animal}') 
    
        
numeros = [1,4,6,2]

# for numero,animal in zip(numeros, animales):
#     print(f'El numero es: {numero} y el animal es: {animal}')
for num, i in enumerate(numeros):
    print(f'El numero es: {num} y el indice es: {i}')