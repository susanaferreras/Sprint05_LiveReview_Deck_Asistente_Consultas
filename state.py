"""state.py -- FASE 2. La memoria de la sesion. Sin prints."""

from config import WINDOW


def inicializar_estado(user_profile=None):
    """Ya hecho: el estado inicial de la sesion."""
    return {
        "user_profile": dict(user_profile or {}),
        "messages": [],                 # [{"role": "user"|"model", "text": "..."}]
        "consultas_clasificadas": [],
    }


def append_user(state, texto):
    """TODO 8a: anade {"role": "user", "text": texto.strip()} a messages."""
    
    state["messages"].append({"role": "user", "text": texto.strip()})

    #raise NotImplementedError("Implementa append_user en state.py")


def append_model(state, texto):
    """TODO 8b: anade {"role": "model", "text": texto.strip()} a messages."""

    state["messages"].append({"role": "model", "text": texto.strip()})
    #raise NotImplementedError("Implementa append_model en state.py")


def ultimos_n(state, n=WINDOW):
    """TODO 8c: los ultimos n mensajes. Con n <= 0, lista vacia.

    Cuidado con messages[-0:], que devuelve la lista entera.
    """
    if n <= 0:
        return []

    return state["messages"][-n:]

    #raise NotImplementedError("Implementa ultimos_n en state.py")
