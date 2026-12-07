""" DÍA 3
RETO 3. ¿PUEDE ENCENDERSE LA BOMBA?
Python para ingenieros

PLANTEAMIENTO:
En el reto anterior calculaste el consumo eléctrico de una bomba. Ahora desarrollarás un programa que determine si puede encenderse según las condiciones de operación.
"""

nombre= input("Nombre de la instalacion: ")
nivel_actual=int(input("Nivel actual del deposito: "))
temperatura=int(input("Temperatura del motor (Celsius): "))
disponibilidad= int(input("Disponibilidad de energia (Escribe 1 si hay suministro o 0 si no hay): "))

#PROCESO Y DECISIONES:
if nivel_actual >= 0 and nivel_actual <=100:
    print("\nEncendido permitido")
    print("Nivel de deposito igual o superior al 90%")
    if temperatura < 70:
        print("Temperatura del motor igual o superior a 70°C")
        if disponibilidad == 1:
            print("Con suministro electrico")
        elif disponibilidad ==0:
            print("Sin suministro electrico")
        else:
            print("Datos invalido. Revisa los valores ingresados")
    else:
        print("Encendido bloqueado por temperatura.")
else:
    print("Encendido bloqueado por nivel.")

""" ¿Por qué las condiciones de encendido deben unirse con “and”?
  ¿Qué podría ocurrir si utilizaras “or”?

  porque ambas deben ser verdaderas para que la condicion de frontera se cumpla
  y si se hacen con or, basta con que al menos una de las dos condiciones (nivel_actual >= 0 or nivel_actual <=100)
  se cumpla para que se ejecute la primera condicion, y para este caso coupamos que ambas sean verdaderas
    """ 