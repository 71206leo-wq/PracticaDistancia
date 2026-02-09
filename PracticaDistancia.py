import os
import math

os.system("cls")

print("Calculo distancia entre los dos puntos/n")

x1= float(input("Ingresa el valor de x1: "))
x2= float(input("Ingresa el valor de x2: "))
y1= float(input("Ingresa el valor de y1: "))
y2= float(input("Ingresa el valor de y2: "))

distancia= math.sqrt((x2 - x1) ** 2 + (y2 - y1) ** 2)

print(f"\nLa distancia entre p1({x1},{x2}) y p2 ({x2},{y2}) es igual a: {round(distancia, 2)}")