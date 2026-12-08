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
    raise NotImplementedError("Implementa seleccionar_faq en context.py")
