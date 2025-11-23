class ValidadorContrasena:

    def __init__(self, reglas: list):
        self.reglas = reglas   # Inyección de dependencias

    def validar(self, contrasena: str, usuario: str = "") -> list:
        errores = []

        for regla in self.reglas:
            if not regla.validar(contrasena, usuario):
                errores.append(regla.mensaje_error())

        return errores
