# a >= b a mayor o igual que b
# a <= b a menor o igual que b
# a < b a menor que b
# a > b a mayor que b
# a != b distinto
# a == b igual
falso = 2 == 4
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
    print("basado")
# para evaluar más de una condición usaremos or y and, es información muy básica y no voy a ejemplificar.
