lista = []  # lista vacía.
print(lista)
lista1 = [1, 2, 3]
print(lista1)
lista1.append(4)  # con el .append podremos agregar elementos a nuestras listas.
print(lista1)
lista1.clear()  # con el .clear podemos borrar el contenido de una lista.
print(lista1)
lista2 = [1, 2, 3, 4]
lista3 = lista2.copy()  # con .copy podemos copiar listas.
lista2.append(5)
print(lista2, lista3)
print(lista2.count(4))  # contar cuántas veces se repite en lista2 el valor 4. 1
print(lista3.count(6))  # devuelve 0 porque no contiene ningún 6. 0
print(len(lista2))  # cuenta la cantidad de elementos que se encuentran en una lista. 5
print(len(lista3))  # 4
print(len(lista1))  # 0
# para imprimir elementos concretos que se encuentran en una lista haremos lo siguiente.
# si quieremos acceder al primer elemento tendremos que elegir la posicion 0(n-1).
print(lista3[0])  # 1
print(" ")
# lista2.pop() # elimina el último elemento que se encuentra dentro de nuestra lista.
lista2.remove(3)
print(lista2)
lista.reverse()  # cambia el orden de la lista.
lista.sort()  # todos los miembros tienen que ser el mismo tipo de dato.
tupla = ("hola", "mundo", "soy", "tupla")
print(tupla)
print(tupla.index("soy"))  # devuelve la ubicación del elemento.
# para transformar una tupla a una lista hacemos lo siguiente.
listadelatupla = list(tupla)
print(listadelatupla)


lista = list("Python is awesome")

# Mostrar la lista
print("lista = ", lista)
# acceso a un miembro de la lista (get)
print("lista[4] = ", lista[4])
print("lista[-3] = ", lista[-3])

# extracción de sub-lista
print("lista[:6] = ", lista[:6])
print("lista[7:9] = ", lista[7:9])
print("lista[10:] = ", lista[10:])
print("lista[2::5] = ", lista[2::5])
print("lista[-3::-6] = ", lista[-3::-6])

# escritura de un miembro de la lista (set)
lista[11] = "b"
print("""lista[11] = "b" """)
print("lista = ", lista)

print("""lista[13:15] = "fg" """)
lista[13:15] = "fg"
print("lista = ", lista)

# eliminar un miembro de la lista (del)
print("""del lista[15]""")
del lista[15]
print("lista = ", lista)

print("""lista.remove("y")""")
lista.remove("y")
print("lista = ", lista)

print("""while " " in lista: lista.remove(" ")""")
while " " in lista:
    lista.remove(" ")
print("lista = ", lista)

print("""del lista[:7]""")
del lista[:7]
print("lista = ", lista)

# Eliminar el último elemento (y devolverlo)
print("""lista.pop() -> Devuelve :""", lista.pop())
print("lista = ", lista)

# Agregar un elemento al final de la lista
print("""lista.append("h")""")
lista.append("h")
print("lista = ", lista)

# Agregar un elemento en cualquier lugar de la lista
print("""lista.insert(2, "d")""")
lista.insert(2, "d")
print("lista = ", lista)

print("""lista.insert(2, "c")""")
lista.insert(2, "c")
print("lista = ", lista)

# Concatenación de una lista
print("""lista.extend(["i", "j"])""")
lista.extend(["i", "j"])
print("lista = ", lista)

#
# Ejercicio 1: Utilice las funciones anteriores para agregar elementos faltantes
# Ejercicio 2: Utilice las funciones anteriores para elminar elementos sobrantes

def ejercicio1():
    lista = ["P", "t"]
    # TODO
    assert "".join(lista) == "Python"

def ejercicio2():
    lista = [1, 4, 2, 5, 4, 3, 4, 7, 5, 8, 9]
    # TODO
    assert lista == list(range(1, 6))

#Azar
    
from random import choice, sample, shuffle

cartas = [chr(x) for x in range(0x1f0a1, 0x1f0af)]

print("He aquí las cartas presentadas: ", " ".join(cartas))

print("Selecciona una al azar:", " ".join(choice(cartas)))
print("Selecciona cinco al azar:", " ".join(sample(cartas, 5)))
shuffle(cartas)
print("Las mezcla:", " ".join(cartas))

#Iteración

from itertools import chain, product, repeat, cycle

lista = list("abc")

print("1\ Recorrido clásico de una lista")
for letra in lista:
    print(letra)

print("2\ Si necesitamos un índice")
for indice, letra in enumerate(lista):
    print("índice {}, letra {}".format(indice, letra))

print("3\ No hacer esto")
array = [lista, lista]

array[0][0] = "X"
print("array = {}".format(array), "lista = {}".format(lista), sep="\n")

print("4\ Recorrer un array")
lista = list("abc")

array = [lista[:], [c.upper() for c in lista]]

for linea in array:
    for case in linea:
        print(case)

print("5\ Recorrer plano un array")
for case in chain.from_iterable(array):
    print(case)

print("6\ Si necesitamos un índice")
for i, linea in enumerate(array):
    for j, case in enumerate(linea):
        print("array[{}][{}] = {}".format(i, j, case))

print("7\ Recorrido por columna y luego por fila")
transpose = zip(*array)

for j, columna in enumerate(transpose):
    for i, case in enumerate(columna):
        print("array[{}][{}] = {}".format(i, j, case))

print("8\ Arrays creados virtualmente mediante el cruce de dos listas")
lineas = array[1][:]
columnas = [1, 2, 3]

for linea, columna in product(lineas, columnas):
    print("Casilla {}{}".format(linea, columna))

print("9\ Cruzar una lista con un dato único por el producto")
for linea, columna in product("Z", columnas):
    print("Casilla {}{}".format(linea, columna))

print("10\ Cruzar una lista con un dato único por uan repetición")
for linea, columna in zip(repeat("Z"), columnas):
    print("Casilla {}{}".format(linea, columna))

print("11\ Cruzar una lista con otra cíclica")
for numero, letra in zip(range(10), cycle("ABC")):
    print("Casilla {}{}".format(letra, numero))

#Ordenación

frase = "Ah! La frase a ordenar se ha declarado con éxito."

frase = frase.replace("!", "").replace(".", "")

palabras = frase.split()

print("palabras no ordenadas: {}".format(palabras))

palabras.sort()

print("Ordenación simple: {}".format(palabras))

palabras.sort(key=str.lower)

print("Tratar mayúsculas: {}".format(palabras))

translation = str.maketrans(
   "àäâéèëêïîöôùüûÿŷç_-",
   "aaaeeeeiioouuuyyc  ",
   "#~.?,;:!")

print("Diccionario de reemplazo", translation)

def transformation(x):
    return x.lower().translate(translation)

palabras.sort(key=transformation)

print("Acentos tratados: {}".format(palabras))




