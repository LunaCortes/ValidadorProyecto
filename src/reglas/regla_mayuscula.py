from interfaces.regla_validacion import ReglaValidacion

class ReglaMayuscula(ReglaValidacion):

    def validar(self, contrasena: str, usuario: str = "") -> bool:
        return any(c.isupper() for c in contrasena)

    def mensaje_error(self) -> str:
        return "Debe contener al menos una mayúscula."
