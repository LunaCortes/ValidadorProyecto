from interfaces.regla_validacion import ReglaValidacion

class ReglaLongitud(ReglaValidacion):

    def validar(self, contrasena: str, usuario: str = "") -> bool:
        return len(contrasena) > 8

    def mensaje_error(self) -> str:
        return "La contraseña debe tener más de 8 caracteres."
