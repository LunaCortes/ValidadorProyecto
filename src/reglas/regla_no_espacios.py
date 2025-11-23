from interfaces.regla_validacion import ReglaValidacion

class ReglaNoEspacios(ReglaValidacion):

    def validar(self, contrasena: str, usuario: str = "") -> bool:
        return " " not in contrasena

    def mensaje_error(self) -> str:
        return "La contraseña no puede contener espacios."
