"""config.py -- reglas del sistema. DADO: no hace falta tocarlo."""

import re

#MODEL = "gemini-3-flash-preview"
#MODEL = "gemini-3-flash"
MODEL = "gemini-3.5-flash-lite"
TEMPERATURA_JSON = 0.0
TEMPERATURA_CHAT = 0.3

# Validacion de la consulta
#PATRON_EMAIL = re.compile(r"[\\w.\\-]+@[\\w.\\-]+\\.[A-Za-z]{2,}") ## NO ES VALIDO, HAY QUE ESCAPAR LA BARRA INVERTIDA
PATRON_EMAIL = re.compile(r"[\w.\-]+@[\w.\-]+\.[A-Za-z]{2,}")  ## VALIDO (CON r Y SIN ESCAPAR LA BARRA INVERTIDA)
#PATRON_EMAIL = re.compile("[\\w.\\-]+@[\\w.\\-]+\\.[A-Za-z]{2,}")  ## VALIDO (SIN r Y ESCAPANDO LA BARRA INVERTIDA)
MIN_CHARS_MENSAJE = 10
MAX_CHARS_MENSAJE = 1000

# Whitelists de la clasificacion
CATEGORIAS = {"academico", "tecnico", "administrativo", "otro"}
PRIORIDADES = {"baja", "media", "alta"}

# Context Engineering
WINDOW = 4                 # cuantos mensajes del chat se reenvian
MAX_ENTRADAS_FAQ = 1       # cuantas entradas del FAQ entran en el prompt
MAX_TOKENS_INPUT = 4000    # presupuesto de contexto
CAMPOS_PERFIL = ("name", "email", "language", "level")
