from modelo_mamifero import Mamifero
from modelo_reptil import Reptil
from modelo_ave import Ave
from modelo_insecto import Insecto
from modelo_pez import Pez

print("\n MAMÍFERO ")
vaca = Mamifero("vaca", 5, "Pradera", "Herbívoro", "Grande", "blancas y negras", "Pelaje corto")
vaca.imprimir_informacion()

print("- REPTIL-")
caiman = Reptil("caiman", 12, "Ríos y pantanos", "Carnívoro", "Grande", "marron", "Escamas duras")
caiman.imprimir_informacion()

print("PEZ ")
sardina= Pez("sardina", 2, "Arrecifes", "Omnívoro", "Mediano", "Azul", "Agua salada")
sardina.imprimir_informacion()

print(" INSECTO -")
mariposa = Insecto("mariposa", 1, "Selva", "nectivoras", "Pequeña", "cafe", 6)
mariposa.imprimir_informacion()

print(" AVE ")
flamenco= Ave("flamenco", 3, "Lagos", "Omnívoro", "Mediano", "rosa", "Pico curvado hacia abajo")
flamenco.imprimir_informacion()