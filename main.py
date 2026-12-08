"""main.py -- las demos. DADO: no hace falta tocarlo.

    python main.py
"""

import json
from pathlib import Path

from context import cargar_faq, seleccionar_faq
from logic import clasificar_consulta, demo_seleccion_faq, responder_chat
from state import inicializar_estado

FAQ_PATH = "data/faq.json"
CONSULTAS_PATH = "data/consultas_ejemplo.json"

TURNOS = [
    "Me llamo Ana y estudio el Sprint 5 del bootcamp.",
    "¿Cuando son las clases en directo?",
    "¿Como me llamo y que sprint estoy estudiando?",
]


def imprimir_resultado(r):
    print(f"[{str(r.get('status', '?')).upper()}] {r.get('mensaje', '')}")
    if r.get("status") == "error":
        for e in r.get("data", {}).get("errores", []):
            print("   -", e)


def demo_verificacion():
    print("0) Verificacion de estructura (sin API)")
    faq = cargar_faq(FAQ_PATH)
    consultas = json.loads(Path(CONSULTAS_PATH).read_text(encoding="utf-8"))
    print(f"  FAQ cargado: {len(faq)} entradas")
    print(f"  Consultas ejemplo: {len(consultas)} registros")
    print("  Estructura OK. Completa los TODO del proyecto.")
    return consultas


def demo_clasificar(consultas):
    print()
    print("1) Validacion + clasificacion JSON")
    for datos in consultas:
        print()
        print(f"--- {datos.get('nombre') or '(sin nombre)'} ---")
        try:
            r = clasificar_consulta(datos)
        except NotImplementedError as e:
            print(f"[PENDIENTE - clasificacion] {e}")
            return
        imprimir_resultado(r)
        if r.get("status") == "ok":
            d = r["data"]
            print(f"   -> {d.get('category')} / {d.get('priority')}: {d.get('summary')}")


def demo_chat():
    print()
    print("2) FAQ filtrado + chat con memoria")
    try:
        print()
        print("Seleccion FAQ: ¿Que es la live review del bootcamp?")
        imprimir_resultado(demo_seleccion_faq(FAQ_PATH, "¿Que es la live review del bootcamp?"))

        faq = cargar_faq(FAQ_PATH)
        state = inicializar_estado({"name": "Ana", "email": "ana@ejemplo.com",
                                    "language": "espanol", "level": "junior"})
        for pregunta in TURNOS:
            print()
            print(f"--- Usuario: {pregunta}")
            r = responder_chat(state, pregunta, seleccionar_faq(faq, pregunta))
            imprimir_resultado(r)
            if r.get("status") == "ok":
                m = r["data"].get("metricas", {})
                print("   ", r["data"]["respuesta"][:300])
                print(f"    metricas: {m.get('elapsed_ms')} ms | "
                      f"in={m.get('prompt_tokens')} out={m.get('output_tokens')}")
    except NotImplementedError as e:
        print(f"[PENDIENTE - chat] {e}")
    except ValueError as e:
        print(f"[ERROR] {e}")


if __name__ == "__main__":
    consultas = demo_verificacion()
    demo_clasificar(consultas)
    demo_chat()
