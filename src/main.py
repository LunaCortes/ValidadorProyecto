from validador_contrasena import ValidadorContrasena

# Importar las reglas
from reglas.regla_longitud import ReglaLongitud
from reglas.regla_numero import ReglaNumero
from reglas.regla_mayuscula import ReglaMayuscula
from reglas.regla_minuscula import ReglaMinuscula
from reglas.regla_especial import ReglaEspecial
from reglas.regla_no_espacios import ReglaNoEspacios
from reglas.regla_no_nombreusuario import ReglaNoNombreUsuario

# Configuración SOLID
reglas = [
    ReglaLongitud(),
    ReglaNumero(),
    ReglaMayuscula(),
    ReglaMinuscula(),
    ReglaEspecial(),
    ReglaNoEspacios(),
    ReglaNoNombreUsuario()
]

validador = ValidadorContrasena(reglas)

usuario = input("Usuario: ")
contrasena = input("Contraseña: ")

errores = validador.validar(contrasena, usuario)

if errores:
    print("\n❌ Errores:")
    for e in errores:
        print(" -", e)
else:
    print("\n✔️ Contraseña válida.")
