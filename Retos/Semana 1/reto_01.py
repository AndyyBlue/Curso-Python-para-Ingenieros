""" DÍA 1
RETO 1. ¿Cuánto tarda en llenarse el depósito?
PLANTEAMIENTO DEL PROBLEMA:
En un laboratorio se necesita estimar el funcionamiento de una bomba. Durante una prueba, la bomba entrega 18 litros de agua en 6 segundos."""
volumen_p=18 #L
tiempo_p=6
volumen=  150 #L
tiempo_need= 20 #s
print("RETO 1. ¿Cuánto tarda en llenarse el depósito?\n")

#calculos:
caudal=volumen_p/tiempo_p #L/s
tiempo_llenar= volumen/caudal
volumen_entregar=caudal*tiempo_need
print("Caudal: ", caudal, "L/s")
print("Tiempo de llenado: ", tiempo_llenar, "s")
print("Volumen entregado en",tiempo_need,"s : ",volumen_entregar, "L")