#Datos: 
t_actual = 1.5
t_max = 7.0
t_medio = 4.0
t_min = 2.5
t_actual_crudo = 3.5
t_medio_crudo = 5.0

# Apartado A: diff en porcentaje entre curso actual y 1. mas rapido, 2. mas lento, 3. medio

# Considero el 100% como el tiempo del curso actual, por lo que:
diff_rapido = (t_min-t_actual) / t_actual * 100
diff_lento = (t_max-t_actual) / t_actual * 100
diff_mmedio = (t_medio-t_actual) / t_actual * 100

print("----------------------------------------")
print(f"El curso actual es un:")
print(f"- {diff_rapido:.2f}% más rápido que el más rapido")
print(f"- {diff_lento:.2f}% más rápido que el más lento")
print(f"- {diff_mmedio:.2f}% más rápido que el medio.")
print("----------------------------------------")

# Apartado B: porcentaje material inservible de este curso, y el promedio

diff_inservible_actual = (t_actual_crudo - t_actual) / t_actual_crudo * 100
diff_inservible_medio = (t_medio_crudo - t_medio) / t_medio_crudo * 100

print (f"El porcentaje de material inservible del curso actual es del {diff_inservible_actual:.2f}%, y el promedio es del {diff_inservible_medio:.2f}%.")

# Apaartado C: A cuantas horas del curso medio equivalen 10 del actual

horas_equivalentes = (t_medio/t_actual) * 10
print(f"10 horas del curso actual equivalen a {horas_equivalentes:.2f} horas del curso medio.")