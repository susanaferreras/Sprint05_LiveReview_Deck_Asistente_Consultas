"""validators.py -- FASE 1. Sin prints."""

from config import MAX_CHARS_MENSAJE, MIN_CHARS_MENSAJE, PATRON_EMAIL


def validar_consulta(datos: dict) -> list[str] | None:
    """TODO 1: lista de errores (vacia si todo esta bien).

    Reglas:
      nombre   no vacio tras strip   -> "Nombre invalido: no puede estar vacio."
      email    casa con PATRON_EMAIL -> "Email invalido: formato incorrecto."
               (si esta vacio        -> "Email invalido: no puede estar vacio.")
      mensaje  entre MIN_CHARS_MENSAJE y MAX_CHARS_MENSAJE caracteres
               -> "Mensaje demasiado corto (minimo N caracteres)."
               -> "Mensaje demasiado largo (maximo N caracteres)."

    La tercera consulta de data/consultas_ejemplo.json tiene que devolver
    VARIOS errores a la vez.
    """

    errores = []

    # validamos el nombre
    nombre = datos.get("nombre", "").strip()

    if not nombre:
        errores.append("Nombre invalido: no puede estar vacio.")

    # validamos el email
    email = datos.get("email", "").strip()

    if not email:
        errores.append("Email invalido: no puede estar vacio.")
    elif not PATRON_EMAIL.match(email):
        errores.append("Email invalido: formato incorrecto.")

    # validamos el mensaje
    mensaje = datos.get("mensaje", "").strip()

    if len(mensaje) < MIN_CHARS_MENSAJE:
        errores.append(f"Mensaje demasiado corto (minimo {MIN_CHARS_MENSAJE} caracteres).")
    elif len(mensaje) > MAX_CHARS_MENSAJE:
        errores.append(f"Mensaje demasiado largo (maximo {MAX_CHARS_MENSAJE} caracteres).")

    return errores if errores else None
    #raise NotImplementedError("Implementa validar_consulta en validators.py")
