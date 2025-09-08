# Teoría de Conjuntos en Python

conjunto1 = {1, 3, 5, 7, 9}
conjunto2 = {1,3,7}

# Verifica si conjunto2 es un subconjunto de conjunto1
#resultado = conjunto2.issubset(conjunto1)  
resultado = conjunto2 <= conjunto1

print("resultado:", resultado  )


# Verifica si conjunto2 es un superconjunto de conjunto1
resultado = conjunto2.issuperset(conjunto1)  
#resultado = conjunto2 > conjunto1


# Verifica si hay algun numero en comun entre los conjuntos
resultado = conjunto1.isdisjoint(conjunto2)
print(resultado)  # Imprime True si no hay elementos en común, False si hay al menos uno