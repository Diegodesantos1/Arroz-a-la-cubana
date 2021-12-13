import random
def player1():
    print("Nombre de jugador 1")
    global jugador1
    jugador1= str(input())
    listajugador1 = []
    global puntuacion1
    for i in range(2):
        num = random.randint(1,6)
        listajugador1.append(num)
    valor1=listajugador1[0]
    valor2=listajugador1[1]
    if valor1 == valor2:
        print(listajugador1)
        puntuacion1 = valor1
        print(f"La puntuacion de {jugador1} es {puntuacion1}")
    else:
        n = 0
        while valor1 != valor2:
            n += 1
            num = random.randint(1,6)
            listajugador1.append(num)
            valor1=listajugador1[n]
            valor2=listajugador1[n +1]
            print(listajugador1)
            if valor1 == valor2:
                puntuacion1 = valor1
                print(f"La puntuacion de {jugador1} es {puntuacion1}")
player1()

def player2():
    print("Nombre de jugador 2")
    global jugador2
    jugador2= str(input())
    listajugador2 = []
    global puntuacion2
    for i in range(2):
        num = random.randint(1,6)
        listajugador2.append(num)
    valor1=listajugador2[0]
    valor2=listajugador2[1]
    if valor1 == valor2:
        print(listajugador2)
        puntuacion2 = valor1
        print(f"La puntuacion de {jugador2} es {puntuacion2}")
    else:
        n = 0
        while valor1 != valor2:
            n += 1
            num = random.randint(1,6)
            listajugador2.append(num)
            valor1=listajugador2[n]
            valor2=listajugador2[n +1]
            print(listajugador2)
            if valor1 == valor2:
                puntuacion2 = valor1
                print(f"La puntuacion de {jugador2} es {puntuacion2}")
player2()

def recuento():
    if puntuacion1 > puntuacion2:
        print(f"Ha ganado {jugador1}")
    elif puntuacion1 < puntuacion2:
        print(f"Ha ganado {jugador2}")
    else:
        print("Empate")
recuento()