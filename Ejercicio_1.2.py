#Datos: 

t = 1
palabras = 2

# Apartado A: Pedir frase random, calcular cuantos segundos tardaria y decir cuantas palabras son: 

frase = input("Introduce una frase: ")

#frase_p = "hello there"
palabras_frase = len(frase.split())
tiempo_tardado = palabras_frase * (t/palabras)
print ("---------------------------")
print(f"Tu frase tiene {palabras_frase} palabras")
print(f"y tardarias {tiempo_tardado:.2f} segundos en decirla.")
print ("---------------------------")

if tiempo_tardado > 60:
    print("Che tampoco te pedi un testamento, eh")
    print("----------------------------")
    
tiempo_tardado_dalto = tiempo_tardado * .7
print(f"Dalto es un capo y solo tarda {tiempo_tardado_dalto:.2f} segundos.")