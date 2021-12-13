import random
import sys

while True:
    print("JUEGO DE DADOS: TRES VALORES")
    valor1 = int(input("Elija un valor del 1 al 6: "))
    valor2 = int(input("Elija otro valor del 1 al 6: "))
    valor3 = int(input("Elija otro valor más del 1 al 6: "))
    listavalores = [valor1, valor2, valor3]
    ndados = int(input("¿Cuántos dados quiere tirar? "))
    listatirada = []

    for i in range(ndados):
        numerorandom = random.randint(1, 6)
        listatirada.append(numerorandom)
    print(
        "Usted ha lanzado los dados "
        + str(ndados)
        + " veces y ha obtenido los siguientes valores: "
        + str(listatirada)
    )

    aciertos = set(listavalores) & set(listatirada)

    aciertoslista = list(aciertos)
    if len(aciertoslista) >= 1:
        print(
            "Has acertado los siguientes valores: "
            + str(set(listavalores) & set(listatirada))
        )
    else:
        print("No has acertado ningún valor.")
    if len(aciertoslista) > ndados / 2:
        print("Has ganado la partida.")
    else:
        print("Lo sentimos, has perdido la partida.")
    sys.exit()
