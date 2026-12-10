"""context.py -- FASE 2. Seleccion de contexto. Sin prints."""

import json
from pathlib import Path

from config import MAX_ENTRADAS_FAQ


def cargar_faq(ruta="data/faq.json"):
    """Ya hecho: lee el FAQ del disco."""
    return json.loads(Path(ruta).read_text(encoding="utf-8"))


def seleccionar_faq(faq, consulta, max_entradas=MAX_ENTRADAS_FAQ):
    """TODO 6: las entradas mas relevantes para la consulta.

    Puntuacion sugerida: +2 por cada keyword de la entrada que aparezca en la
    consulta (sin distinguir mayusculas), +3 si el topic_id aparece en ella.
    Las entradas con 0 puntos no entran. Devuelve como mucho max_entradas,
    ordenadas de mas a menos puntos. Sin coincidencias -> lista vacia.

    NO metas el FAQ entero en el prompt: de eso va este ejercicio.
    """
    # si no hay faq o consulta, salimos con lista vacía
    if not faq or not consulta:
        return []

    # trabajamos con la consulta en minúsculas e inicializamos la lista de puntuacion
    consulta_lower = consulta.lower()
    puntuacion = []

    # recorremos las faq para puntuarlas y anotar las que han obtenido puntos
    for entrada in faq:
        puntos_faq = 0

        # sumamos +2 por cada keyword que aparezca en la consulta
        for kw in entrada.get("keywords", []):
            if kw.lower() in consulta_lower:
                puntos_faq += 2

        # sumamos +3 si el topic_id aparece en la consulta
        topic_id = entrada.get("topic_id", "").lower()
        if topic_id and topic_id in consulta_lower:
            puntos_faq += 3

        # Solo entran las entradas con más de 0 puntos (puntos, entrada)
        if puntos_faq > 0:
            puntuacion.append((puntos_faq, entrada))

    # si no hay ninguna entrada con puntos, devolvemos lista vacía
    if not puntuacion:
        return []
    
    # Ordenamos las puntuadas de más a menos puntos (reverse=True)
    puntuacion.sort(key=lambda x: x[0], reverse=True)

    entradas_seleccionadas = [entrada for _, entrada in puntuacion[:max_entradas]]

    # Devolver solo los diccionarios de entrada, limitados a max_entradas
    return entradas_seleccionadas

    #raise NotImplementedError("Implementa seleccionar_faq en context.py")
