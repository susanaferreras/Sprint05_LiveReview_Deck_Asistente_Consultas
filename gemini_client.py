"""gemini_client.py -- la capa que habla con el modelo. DADO.

Dos funciones: una para pedir JSON y otra para texto libre con metricas.
Fijate en safe_generate_texto: cuenta los tokens ANTES de enviar y se niega
a llamar si el prompt se ha ido de presupuesto.
"""

import time

from google import genai
from google.genai import types

from config import MAX_TOKENS_INPUT, MODEL, TEMPERATURA_CHAT, TEMPERATURA_JSON
from gemini_auth import configurar_api_key

_cliente = None


def cliente():
    global _cliente
    if _cliente is None:
        configurar_api_key()
        _cliente = genai.Client()
    return _cliente


def contar_tokens(texto):
    r = cliente().models.count_tokens(model=MODEL, contents=texto)
    return int(r.total_tokens or 0)


def llamar_gemini_json(prompt):
    """Devuelve el texto crudo, que deberia ser un JSON."""
    r = cliente().models.generate_content(
        model=MODEL,
        contents=prompt,
        config=types.GenerateContentConfig(
            temperature=TEMPERATURA_JSON,
            response_mime_type="application/json",
        ),
    )
    return (r.text or "").strip()


def safe_generate_texto(prompt):
    """Devuelve (texto, metricas). Lanza ValueError si no cabe en presupuesto."""
    tokens = contar_tokens(prompt)
    if tokens > MAX_TOKENS_INPUT:
        raise ValueError(
            f"Prompt demasiado grande: {tokens} tokens (max {MAX_TOKENS_INPUT}). "
            "Recorta el contexto en Python."
        )

    inicio = time.time()
    r = cliente().models.generate_content(
        model=MODEL,
        contents=prompt,
        config=types.GenerateContentConfig(temperature=TEMPERATURA_CHAT),
    )
    elapsed_ms = int((time.time() - inicio) * 1000)
    um = r.usage_metadata
    return (r.text or "").strip(), {
        "elapsed_ms": elapsed_ms,
        "prompt_tokens": getattr(um, "prompt_token_count", None),
        "output_tokens": getattr(um, "candidates_token_count", None),
        "total_tokens": getattr(um, "total_token_count", None),
    }
