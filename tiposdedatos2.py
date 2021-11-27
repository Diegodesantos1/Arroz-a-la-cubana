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
# Rangos:
rango = range(6)
print(rango)
# Diccionarios(para referirnos a un elemento usaremos strings)
diccionario = {"nombre": "Juan", "edad": 18, "color de pelo": "negro"}
print(diccionario)  # {"nombre": "Juan", "edad": 18, "color de pelo": "negro"}
print(diccionario["nombre"])  # Juan
print(diccionario["edad"])  # 18
print(diccionario.get("color de pelo"))  # negro
# para asignar otro valor al diccionario en una de sus características definidas haremos lo siguiente:
diccionario["nombre"] = "Carlos"  # cambiamos el nombre.
print(diccionario)
print(len(diccionario))  # mide la longitud del diccionario.
diccionario["¿sabe programar?"] = "No"
print(diccionario)
diccionario.pop("edad")  # elimina un valor concreto.
print(diccionario)
diccionario.popitem()  # elimina el último valor.
del diccionario["nombre"]  # elimina valor concreto.
print(diccionario)
copia1 = diccionario.copy()  # genera copia del diccionario sobre una variable definida.
copia1.clear()  # borra el contenido de copia1
print(copia1)
# copia2 = dict(copia1)  # también copia.
# print(copia2)
# Diccionarios anidados:
personas = {
    "persona1": {"nombre": "José", "edad": 5},
    "persona2": {"nombre": "Juan", "edad": 6},
}
print(personas)
perros = dict(nombre="Lula", edad=13)  # otra forma de crear diccionarios.
print(perros)
booleano = True  # Booleanos.
booleano2 = False
print(booleano, booleano2)
