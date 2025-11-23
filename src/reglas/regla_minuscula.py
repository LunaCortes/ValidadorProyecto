from interfaces.regla_validacion import ReglaValidacion

class ReglaMinuscula(ReglaValidacion):

    def validar(self, contrasena: str, usuario: str = "") -> bool:
        return any(c.islower() for c in contrasena)

    def mensaje_error(self) -> str:
        return "Debe contener al menos una minúscula."
