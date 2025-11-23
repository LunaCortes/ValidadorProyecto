from validador_de_datos import ValidadorDeDatos

val = ValidadorDeDatos()

datos = {
    "usuario": input("Usuario: "),
    "email": input("Email: "),
    "contrasena": input("Contraseña: ")
}

errores = val.validar_datos_usuario(datos)

if errores:
    print("\n❌ Errores encontrados:")
    for e in errores:
        print(" -", e)
else:
    print("\n✔️ Todos los datos son válidos.")
