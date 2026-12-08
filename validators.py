"""validators.py -- FASE 1. Sin prints."""

from config import MAX_CHARS_MENSAJE, MIN_CHARS_MENSAJE, PATRON_EMAIL


def validar_consulta(datos):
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
    raise NotImplementedError("Implementa validar_consulta en validators.py")
