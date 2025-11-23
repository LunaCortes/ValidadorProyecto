import re

class ValidadorDeDatos:

    # ----------------------------
    # VALIDACIÓN DE CONTRASEÑA
    # ----------------------------
    def validar_contrasena(self, contrasena: str, nombre_usuario: str = "") -> bool:
        if contrasena is None:
            print("La contraseña no puede ser None")
            return False

        if len(contrasena) <= 8:
            print("La contraseña debe tener más de 8 caracteres")
            return False

        if " " in contrasena:
            print("La contraseña no puede contener espacios")
            return False

        especiales = "!@#$%^&*()_-+={}[]|:;\"'<>,.?/"
        tiene_numero = any(c.isdigit() for c in contrasena)
        tiene_especial = any(c in especiales for c in contrasena)
        tiene_mayus = any(c.isupper() for c in contrasena)
        tiene_minus = any(c.islower() for c in contrasena)

        if not tiene_numero:
            print("Debe contener al menos un número")
            return False

        if not tiene_especial:
            print("Debe contener al menos un carácter especial")
            return False

        if not tiene_mayus:
            print("Debe contener al menos una letra mayúscula")
            return False

        if not tiene_minus:
            print("Debe contener al menos una letra minúscula")
            return False

        if nombre_usuario and nombre_usuario.lower() in contrasena.lower():
            print("La contraseña no puede contener partes del nombre de usuario")
            return False

        return True

    # ----------------------------
    # VALIDACIÓN DE EMAIL
    # ----------------------------
    def validar_email(self, email: str) -> bool:
        if email is None or "@" not in email:
            print("Email inválido: debe contener '@'")
            return False

        if "." not in email:
            print("Email inválido: debe contener un dominio como .com")
            return False

        patron = r"^[\w\.-]+@[\w\.-]+\.(com|mx|org|net|edu)$"
        if not re.match(patron, email):
            print("Email inválido: formato incorrecto")
            return False

        return True

    # ----------------------------
    # VALIDACIÓN DE NOMBRE DE USUARIO
    # ----------------------------
    def validar_usuario(self, usuario: str) -> bool:
        if len(usuario) < 4:
            print("El usuario debe tener al menos 4 caracteres")
            return False

        if " " in usuario:
            print("El usuario no puede contener espacios")
            return False

        if not usuario.isalnum():
            print("El usuario solo puede contener letras y números")
            return False

        return True

    # ----------------------------
    # VALIDACIÓN GENERAL DE DATOS
    # ----------------------------
    def validar_datos_usuario(self, datos: dict) -> list:
        errores = []

        usuario = datos.get("usuario", "")
        email = datos.get("email", "")
        contrasena = datos.get("contrasena", "")

        if not self.validar_usuario(usuario):
            errores.append("Usuario inválido")

        if not self.validar_email(email):
            errores.append("Email inválido")

        if not self.validar_contrasena(contrasena, usuario):
            errores.append("Contraseña inválida")

        return errores
