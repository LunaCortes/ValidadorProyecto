from interfaces.regla_validacion import ReglaValidacion

class ReglaEspecial(ReglaValidacion):

    def validar(self, contrasena: str, usuario: str = "") -> bool:
        especiales = "!@#$%^&*()_-+={}[]|:;\"'<>,.?/"
        return any(c in especiales for c in contrasena)

    def mensaje_error(self) -> str:
        return "La contraseña debe incluir un carácter especial."
