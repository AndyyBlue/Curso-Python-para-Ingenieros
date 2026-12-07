"""DÍA 2
RETO 2. ¿CUÁNTO CUESTA OPERAR UNA BOMBA?
PLANTEAMIENTO:
En una instalación se utiliza una bomba eléctrica para llenar un depósito. El encargado necesita estimar cuánta energía consume y cuánto cuesta mantenerla funcionando."""

nombre=input("Nombre de la instalacion: ")
Potencia_E=int(input("Potencia electrica de la bomba (W): "))
horasXdia= int(input("Horas de funcionamiento por dia: "))
dias= int(input("Numero de dias de operacion: "))
precio= float(input("Precio de la energia (en pesos por kilowatt-hora): "))
#Calculos: 
potencia_kW= float(Potencia_E / 1000)
consumo_D= float(potencia_kW*horasXdia) #Diario
consumo_T= float(consumo_D * dias) #consumo Total
costo_T= float(consumo_T * precio) #costo Total
"""Considera que la bomba trabaja a potencia constante durante las horas indicadas. 
El costo corresponde únicamente a la energía consumida, sin cargos adicionales."""

print("\nResultados:")
print(f"Nombre de la instalacion: {nombre}")
print(f"Potencia en kW: {potencia_kW:.2f} kW")
print(f"Consumo diario: {consumo_D:.2f}, kWh")
print(f"Consumo total: ${consumo_T:.2f}, kWh")
print(f"Costo total: ${costo_T:.2f}")

"""Si la bomba funcionara el doble de horas cada día,
  ¿qué ocurriría con el consumo y el costo? Explica por qué.
  Se duplicarian tambien:
Potencia en kW: 1.50 kW
Consumo diario: 12.00, kWh
Consumo total: $240.00, kWh
Costo total: $600.00
  """