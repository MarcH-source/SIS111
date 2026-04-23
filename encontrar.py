#elaborar un algoritmo dado un numero limite = n de aleatorio entre 1 y 100, encontrar las coincidencias de x

import random;
def generar(limite):
    numerosRan = []
    numerosRan.append()
    for count in range(limite):
        numero = random.randint(1,100)
        numerosRan.append(numero)
    return numerosRan
    
def buscar(x, limite):
    coin = 0
    aleatorios = generar(limite)
    for numero in generar(limite):
        if(numero==x): coin+=1
    return {"mensaje":f"Numero de coincidencias para (x) es de: {coin}", "resultado":aleatorios}



print('**Aleatoriios Pares Impares**')
print('Introduzca el Limite: ')
limite = int(input())
print('introduzca el numero que desea buscar: ')
