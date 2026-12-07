""" DÍA 4
RETO 4. DE UNA LECTURA A UN MONITOREO REPETIDO
Python para ingenieros

PLANTEAMIENTO
En el reto anterior determinaste si una bomba podia encenderse a partir de una lectura. 
Ahora ampliarás el programa para revisar varias lecturas y simular el llenado de un déposito.
"""

nombre= input("Nombre de la instalacion: ")

for i in range(1,6):
    nivel_actual=int(input("\nNivel actual del deposito: "))
    temperatura=int(input("Temperatura del motor (Celsius): "))
    disponibilidad= int(input("Disponibilidad del suministro electrico (Escribe 1 si hay suministro o 0 si no hay): "))

    if(nivel_actual <90) and temperatura<70 and disponibilidad==1:
        print(f"Encendiendo el motor #{i}")
    if nivel_actual >= 90:
        print("El nivel es muy alto")
    elif temperatura>=70:
        print("La temperatura es muy alta")
    elif disponibilidad==0:
        print("No hay suministro electrico")
    else:
        print(f"Encendido #{i} bloqueado")

print("Lecturas validas: ", i)
print("Lecturas invalidas: ", i)

"""PARTE 2. SIMULACIÓN DE LLENADO

Realiza una simulación independiente de las cinco lecturas anteriores, 
suponiendo condiciones adecuadas de temperatura y energía.
"""
print("\n==============PARTE 2============")
Capacidad=100 #L
volumen_i=0 #L
volumen_O=90 #L
caudal=15 #L/min
intervalo= 1 #min
max_min=int(input("Ingrese el maximo de minutos que permitira simular: "))
while max_min <= 0:
    max_min=int(input("Debe ser mayor a cero: "))

tiempo=0
while tiempo < max_min or Vol_Act < volumen_O:
    tiempo+=1    
    Vol_añadido= caudal*intervalo
    Vol_Act+= Vol_añadido
    print(f"Minuto {tiempo}: {Vol_Act} L")

print("Tiempo transcurrido: ", tiempo)
print("Volumen alcanzado: ", Vol_Act)

if Vol_Act >= volumen_O:
    print("Motivo de parada: se alcanzó el volumen objetivo.")
else:
    print("Motivo de parada: se alcanzó el límite de tiempo.")
"""
¿Por qué resulta conveniente usar for en la primera parte
y while en la simulación?
Porque en la primera parte sabemos exactamente que se deben
realizar 5 lecturas, mientras que en la simulacion no sabemos
cuántas iteraciones serán necesarias para alcanzar el objetivo.

¿Qué sucedería si el volumen nunca se actualizara y no
existiera un límite de tiempo?
El ciclo podria ejecutarse indefinidamente porque nunca se
alcanzaria la condicion de salida
"""    
    
