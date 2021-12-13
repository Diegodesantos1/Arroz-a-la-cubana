# los objetos son un tipo de dato que contiene propiedades y métodos
# vamos a crear objetos agrunpando propiedades y métodos
# un ejemplo de objeto es el de usuario que tendrá username, correo y contraseña
"""class Usuario:
    nombre = "Juan"
    apellido = "Medina"


usuario = Usuario()

print(usuario.nombre, usuario.apellido)"""


class Usuario:
    def __init__(self, nombre, apellido):
        self.nombre = nombre
        self.apellido = apellido


usuario = Usuario("Juan", "Medina")
print(usuario.nombre, usuario.apellido)
