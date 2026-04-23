#crea un programa que en un rango de numeros de 1 al 100 aleatorios genere dos listas
# cantidad n numeros aleatorios 
# una de numeros pares y otro de impares, 
#deberá mostrar el total de la suma de la lista de pares y la de impares


import random
n = 20
pares = []
impares = []

for i in range(n):
    numero = random.randint(1, 100)
    if numero % 2 == 0:
        pares.append(numero)
    else:
        impares.append(numero)

lista = []
for i in range(20):
    lista.append(random.randint(1, 100))


print("Lista de números pares:", pares)
print("Lista de números impares:", impares)

pares = sum(pares)
impares = sum(impares)

print("Suma Total de numeros Pares", pares)
print("Suma Total de numeros Impares", impares)


