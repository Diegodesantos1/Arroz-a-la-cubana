# a >= b a mayor o igual que b
# a <= b a menor o igual que b
# a < b a menor que b
# a > b a mayor que b
# a != b distinto
# a == b igual
"""falso = 2 == 4
print(falso)  # Salida: False
verdadero = 5 >= 5
print(verdadero)  # Salida: True
# En este lenguaje es muy importante mantener el código bien identado.
if 2 > 3:
    print("Esto no se va a imprimir porque es mentira.")  # Salida: -
if 2 > 1:
    print("2 es mayor que 1.")  # Salida: 2 es mayor que 1.
elif 3 < 6:
    print(
        "3 es menor que 6."
    )  # No se ejecuta si es que if es verdadera. No devuelve nada
else:
    print(
        "No va a ejecutarse ya que todas las intrucciones anteriores tendrían que haber sido falsas."
    )

if 3 == 5:
    print("locura")
else:
    print("menos mal")
# if en una sola línea.
if 2 < 5:
    print("basado") """
# para evaluar más de una condición usaremos or y and, es información muy básica y no voy a ejemplificar.
# con or si es que una de las dos condiciones devuelve True se ejecuta.
# con and se tienen que cumplir las dos condiciones para que se ejecute.
# En este juego tendremos que adivinar si algo existe o no en una lista.
"""dato = input("Ingrese dato: ")
lista = ["Hola", "Mundo", "Perro"]
if lista.count(dato) > 0:
    print("El dato existe", dato)
else:
    print("El dato no existe", dato)"""
# calculadora que suma.
"""primero = input("Ingrese un número: ")

try:
    primero = int(primero)
except:
    primero = "error"
if primero == "error":
    print("Tonto")
    exit()

segundo = input("Ingrese otro número: ")

try:
    segundo = int(segundo)
except:
    segundo = "error"

if primero == "error" or segundo == "error":
    print("Ingresaste mal un dato, solo puedes introducir números.")
else:
    print("La suma de los números que has introducido da " + str(primero + segundo))"""
