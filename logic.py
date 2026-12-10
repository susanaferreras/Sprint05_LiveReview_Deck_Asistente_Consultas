"""logic.py -- orquesta. Devuelve dicts, nunca imprime."""

import json

from config import CATEGORIAS, PRIORIDADES, WINDOW
from context import cargar_faq, seleccionar_faq
from gemini_client import llamar_gemini_json, safe_generate_texto
from prompts import build_chat_prompt, build_clasificacion_prompt
from state import append_model, append_user, ultimos_n
import state
from validators import validar_consulta


# ── helpers ya hechos: usalos, no los reescribas ────────────────────────────
def respuesta_ok(mensaje, data=None):
    return {"status": "ok", "mensaje": mensaje, "data": data or {}}


def respuesta_error(mensaje, errores):
    return {"status": "error", "mensaje": mensaje, "data": {"errores": errores}}


def demo_seleccion_faq(faq_path, consulta):
    """Ya hecho: prueba la seleccion de FAQ sin pasar por el chat."""
    faq = cargar_faq(faq_path)
    entradas = seleccionar_faq(faq, consulta)
    if not entradas:
        return respuesta_error("Sin FAQ relevante", ["Ninguna entrada encaja con la consulta."])
    return respuesta_ok("Entrada FAQ seleccionada",
                        {"topic_id": entradas[0]["topic_id"], "entry": entradas[0]})


# ── FASE 1 ──────────────────────────────────────────────────────────────────
def parsear_clasificacion(raw):
    """TODO 3: el dict validado, o ValueError con un mensaje claro.

    Rechaza: JSON mal formado, que no sea un objeto, que falten claves
    (category, priority, summary), y valores fuera de CATEGORIAS / PRIORIDADES.
    """
    
    try:
        data = json.loads(raw)
    except json.JSONDecodeError as e:
        raise ValueError(f"JSON mal formado: {e.msg}")
    
    # Verificar que sea un objeto
    if not isinstance(data, dict):
        raise ValueError("La salida no es un objeto JSON válido.")

    # Verificar claves requeridas
    required_keys = {"category", "priority", "summary"}
    if not required_keys.issubset(data.keys()):
        missing = required_keys - data.keys()
        raise ValueError(f"Faltan claves requeridas: {', '.join(missing)}")

    # Verificar valores válidos
    if data["category"] not in CATEGORIAS:
        raise ValueError(f"Category inválida: {data['category']}")
    if data["priority"] not in PRIORIDADES:
        raise ValueError(f"Priority inválida: {data['priority']}")

    return data
    
    #raise NotImplementedError("Implementa parsear_clasificacion en logic.py")


def clasificar_consulta(datos):
    """TODO 4: el pipeline de la fase 1, devolviendo siempre el contrato.

        validar_consulta(datos)
          - con errores -> respuesta_error("Consulta invalida", errores)
          - sin errores -> build_clasificacion_prompt(datos["mensaje"])
                           -> llamar_gemini_json(prompt)
                           -> parsear_clasificacion(raw)
                           -> respuesta_ok("Clasificacion completada", obj)

    Si parsear_clasificacion lanza ValueError, devuelve
    respuesta_error("Salida del modelo invalida", [str(e)]).
    """

    errores = validar_consulta(datos)

    if errores:
        return respuesta_error("Consulta invalida", errores) 
    else:      
        # construimos el prompt
        prompt = build_clasificacion_prompt(datos["mensaje"])
        
        # llamamos al modelo
        raw = llamar_gemini_json(prompt) 

        # parseamos la salida (capturamos el valueeror)
        try:
            data = parsear_clasificacion(raw)

        except ValueError as e:
            return respuesta_error("Salida del modelo invalida", [str(e)])  

        return respuesta_ok("Clasificacion completada", data)
    
    #raise NotImplementedError("Implementa clasificar_consulta en logic.py")


# ── FASE 2 ──────────────────────────────────────────────────────────────────
def responder_chat(state, pregunta, faq_entries):
    """TODO 9: un turno de chat.

        - pregunta vacia -> respuesta_error("Pregunta vacia", [...])
        - build_chat_prompt(pregunta, state["user_profile"], faq_entries,
                            ultimos_n(state, WINDOW))
        - safe_generate_texto(prompt)   (puede lanzar ValueError si no cabe)
        - append_user y append_model DESPUES de la respuesta correcta
        - respuesta_ok("Respuesta generada", {"respuesta": texto,
                                              "metricas": metricas})
    """

    if not pregunta.strip():
        return respuesta_error("Pregunta vacia", ["La pregunta no puede estar vacia"])

    prompt = build_chat_prompt(pregunta, 
                               state["user_profile"], 
                               faq_entries, 
                               ultimos_n(state, WINDOW))

    if not prompt.strip():
        return respuesta_error("Prompt vacio", ["El prompt generado no puede estar vacio"])

    try:
        texto, metricas = safe_generate_texto(prompt)

    except ValueError as e:
        return respuesta_error("Error al generar respuesta", [str(e)])
    
    except Exception as e:
        return respuesta_error("Error al llamar al modelo", [str(e)])

    append_user(state, pregunta)
    append_model(state, texto)

    return respuesta_ok("Respuesta generada", {"respuesta": texto, "metricas": metricas})
    
    #raise NotImplementedError("Implementa responder_chat en logic.py")
