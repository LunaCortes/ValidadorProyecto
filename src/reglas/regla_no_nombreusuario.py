from interfaces.regla_validacion import ReglaValidacion

class ReglaNoNombreUsuario(ReglaValidacion):

    def validar(self, contrasena: str, usuario: str = "") -> bool:
        if not usuario:
            return True
        return usuario.lower() not in contrasena.lower()

    def mensaje_error(self) -> str:
        return "La contraseña no puede contener el nombre de usuario."
