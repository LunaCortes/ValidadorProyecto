from interfaces.regla_validacion import ReglaValidacion

class ReglaNumero(ReglaValidacion):

    def validar(self, contrasena: str, usuario: str = "") -> bool:
        return any(c.isdigit() for c in contrasena)

    def mensaje_error(self) -> str:
        return "La contraseña debe incluir al menos un número."
