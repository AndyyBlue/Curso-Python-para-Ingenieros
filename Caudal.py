"""Calculo del Caudal
Dentro de este programa vamos a calcular el caudal
Formula: Q= V * A
Problema: estimar el volumen entregado a:
3 L/s
20 s
"""
caudal= float(input("Ingresa el caudal (Q): "))
tiempo= float(input("Ingresa el tiempo (s):"))
#volumen= caudal * tiempo
print(f"El volumen entregado es: {caudal*tiempo} L")