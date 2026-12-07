#el rango empieza en 1 y termina en 5 (n-1)
for numero in range(1,6):
    print("Iteracion: ",numero)

print("Recorrido terminado")

ensayos= int(input("Ingresa la cantidad de ensayos a realizar: "))

for numero_ensayo in range(1,ensayos+1):
    volumen=float(input("Ingresa el volumen del agua en litros: "))
    tiempo= float(input("Ingresa el tiempo en segundos: "))

    caudal_l_s= volumen/tiempo
    print(f"Ensayo {numero_ensayo}: {caudal_l_s:.4f} L/s")
