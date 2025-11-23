# Proyecto Validador de Contraseñas 

Problema Inicial
El validador original tenía estas características:

    -Validación rígida en un solo método
    -Muchas condiciones if/else
    -Sin posibilidad de reutilización o extensión modular
    -Violación de todos los principios SOLID:
        -SRP: Un método hacía demasiadas cosas
        -OCP: No se podían agregar reglas nuevas sin modificar el código
        -LSP: No existían abstracciones
        -ISP: Todo estaba junto, sin interfaces
        -DIP: El código dependía de detalles, no de abstracciones
