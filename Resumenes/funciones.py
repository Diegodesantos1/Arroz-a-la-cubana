def mifuncion():
    print("Esta es mi nueva función.")


mifuncion()


def imprimedato(argumento1):
    print("Mi argumento es ", argumento1)


imprimedato(5)

print(" ")


def imprimenombre(nombre, apellido):
    print("El nombre completo es:", nombre, apellido)


imprimenombre("Juan", "Medina")


def imprimenombres(*nombre):
    print("El nombre es:", nombre)


imprimenombres("Juan", "María")  # Devuelve tupla con los dos nombres.
