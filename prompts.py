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

    return f"{ROLE_CLASIFICADOR}\n\n{TASK_CLASIFICAR}\n\nMensaje:\n{ (mensaje or "")}"
    # raise NotImplementedError("Implementa build_clasificacion_prompt en prompts.py")


def build_perfil_block(profile):
    """TODO 7a: bloque entre "--- PERFIL DEL ALUMNO ---" y "--- FIN PERFIL ---",
    con una linea "- clave: valor" por cada campo de CAMPOS_PERFIL que exista.
    Si profile esta vacio, devuelve ""."""

    if not profile:
        return ""

    lineas = []  

    #recorremos los campos del perfil para ver si están en el profile recibido
    for key in CAMPOS_PERFIL:  
        if key in profile:
            valor = profile[key]
            if valor:
                lineas.append(f"- {key}: {valor}")

    # si no se han encontrado campos, devolvemos cadena vacía
    if not lineas:
        return ""

    # insetamos el inicio del bloque y añadimos el final
    lineas.insert(0, "--- PERFIL DEL ALUMNO ---")
    lineas.append("--- FIN PERFIL ---")

    # devolvemos las líneas separadas por saltos de línea
    return "\n".join(lineas)

    # raise NotImplementedError("Implementa build_perfil_block en prompts.py")


def build_faq_block(faq_entries):
    """TODO 7b: bloque entre "--- FAQ BOOTCAMP ---" y "--- FIN FAQ ---", con
    "P: ..." y "R: ..." por entrada. Lista vacia -> ""."""

    if not faq_entries:
        return ""

    lineas = []  

    #recorremos los campos de las faq para cargar pregunta/respuesta
    for entrada in faq_entries:
        pregunta = entrada.get("question", "")
        respuesta = entrada.get("answer", "")
        if pregunta and respuesta:
            lineas.append(f"P: {pregunta}")
            lineas.append(f"R: {respuesta}")
            lineas.append("")
    
    # si no se han encontrado campos, devolvemos cadena vacía
    if not lineas:
        return ""

    # insetamos el inicio del bloque y añadimos el final
    lineas.insert(0, "--- FAQ BOOTCAMP ---")
    lineas.append("--- FIN FAQ ---")

    # devolvemos las líneas separadas por saltos de línea
    return "\n".join(lineas)

    #raise NotImplementedError("Implementa build_faq_block en prompts.py")


def build_historial_block(messages):
    """TODO 7c: bloque entre "--- HISTORIAL ---" y "--- FIN HISTORIAL ---",
    una linea "role: text" por mensaje. Lista vacia -> ""."""

    if not messages:
        return ""

    lineas = []  

    #recorremos los campos de messages para obtener role y text
    for message in messages:
        role = message.get("role", "")
        text = message.get("text", "")

        if role and text:
            lineas.append(f"{role}: {text}")
    
    # si no se han encontrado campos, devolvemos cadena vacía
    if not lineas:
        return ""

    # insetamos el inicio del bloque y añadimos el final
    lineas.insert(0, "--- HISTORIAL ---")
    lineas.append("--- FIN HISTORIAL ---")

    # devolvemos las líneas separadas por saltos de línea
    return "\n".join(lineas)

    #raise NotImplementedError("Implementa build_historial_block en prompts.py")


def build_chat_prompt(pregunta, profile, faq_entries, recent_messages):
    """TODO 7d: rellena PLANTILLA_CHAT con los tres bloques y la pregunta."""

    plantilla = PLANTILLA_CHAT.format(
        perfil=build_perfil_block(profile),
        faq=build_faq_block(faq_entries),
        historial=build_historial_block(recent_messages),
        pregunta=pregunta
    )
    
    return plantilla

    # raise NotImplementedError("Implementa build_chat_prompt en prompts.py")
