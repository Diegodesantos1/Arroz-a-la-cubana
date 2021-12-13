while True:

    print("LAS MISMAS CIFRAS")

    numero = int(input("Escriba un número positivo menor que 1000: "))
    numerostr = str(numero)
    if numero > 999:
        print("¡No ha escrito un número positivo menor que 1000!")
    elif numero <= 999:
        numero2 = int(input("Escriba otro número positivo menor que 1000:"))
        numero2str = str(numero2)
        numerolista = list(numerostr)
        numerolistajoined = ", ".join(numerolista)
        print("Las cifras del primer número son " + str(numerolistajoined))
        numerolista2 = list(numero2str)
        numerolista2joined = ", ".join(numerolista2)
        print("Las cifras del segundo número son " + str(numerolista2joined))
        print("Elementos en común: ", set(numerolista) & set(numerolista2))
        if set(numerolista) == set(numerolista2):
            print("¡Son las mismas cifras!")
        else:
            print("No son las mismas cifras.")
