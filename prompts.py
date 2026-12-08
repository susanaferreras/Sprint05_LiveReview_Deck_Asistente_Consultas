"""prompts.py -- solo construye texto. Nunca llama al modelo. Sin prints."""

from config import CAMPOS_PERFIL, CATEGORIAS, PRIORIDADES

ROLE_CLASIFICADOR = (
    "Eres un analista de consultas del bootcamp. Devuelves solo JSON valido."
)

TASK_CLASIFICAR = f"""Tarea: clasifica la consulta de un alumno.

Devuelve EXCLUSIVAMENTE un objeto JSON valido, sin markdown ni texto extra,
con estas claves:
- "category": una de: {", ".join(sorted(CATEGORIAS))}
- "priority": una de: {", ".join(sorted(PRIORIDADES))}
- "summary": resumen en una frase"""

PLANTILLA_CHAT = """Eres el asistente de consultas del bootcamp de AI Engineering.
Responde en espanol, de forma concreta y sin inventar nada que no este en el
contexto. Si algo no consta, dilo.

{perfil}

{faq}

{historial}

Pregunta actual del alumno:
{pregunta}"""


def build_clasificacion_prompt(mensaje):
    """TODO 2: ROLE_CLASIFICADOR, TASK_CLASIFICAR y el mensaje al final,
    precedido de la linea "Mensaje:". Solo ensambla strings."""

    return f"{ROLE_CLASIFICADOR}\n\n{TASK_CLASIFICAR}\n\nMensaje:\n{mensaje}"
    # raise NotImplementedError("Implementa build_clasificacion_prompt en prompts.py")


def build_perfil_block(profile):
    """TODO 7a: bloque entre "--- PERFIL DEL ALUMNO ---" y "--- FIN PERFIL ---",
    con una linea "- clave: valor" por cada campo de CAMPOS_PERFIL que exista.
    Si profile esta vacio, devuelve ""."""
    raise NotImplementedError("Implementa build_perfil_block en prompts.py")


def build_faq_block(faq_entries):
    """TODO 7b: bloque entre "--- FAQ BOOTCAMP ---" y "--- FIN FAQ ---", con
    "P: ..." y "R: ..." por entrada. Lista vacia -> ""."""
    raise NotImplementedError("Implementa build_faq_block en prompts.py")


def build_historial_block(messages):
    """TODO 7c: bloque entre "--- HISTORIAL ---" y "--- FIN HISTORIAL ---",
    una linea "role: text" por mensaje. Lista vacia -> ""."""
    raise NotImplementedError("Implementa build_historial_block en prompts.py")


def build_chat_prompt(pregunta, profile, faq_entries, recent_messages):
    """TODO 7d: rellena PLANTILLA_CHAT con los tres bloques y la pregunta."""
    raise NotImplementedError("Implementa build_chat_prompt en prompts.py")
