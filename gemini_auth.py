"""gemini_auth.py -- la clave. DADO: no hace falta tocarlo."""

import getpass
import os

from dotenv import load_dotenv


def configurar_api_key():
    load_dotenv()
    if not os.getenv("GEMINI_API_KEY"):
        os.environ["GEMINI_API_KEY"] = getpass.getpass(
            "Pega aqui tu GEMINI_API_KEY (entrada oculta): "
        )
    return bool(os.getenv("GEMINI_API_KEY"))
