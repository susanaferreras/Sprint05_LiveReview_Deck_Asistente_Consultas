# Practica Sprint 05 - Asistente de consultas del bootcamp

Practica integradora del Sprint 5 (Prompt & Context Engineering). Construiras un
asistente que:

1. **Recibe consultas** de alumnos (nombre, email, mensaje).
2. **Valida** los datos en Python, antes de gastar una sola llamada.
3. **Clasifica** el mensaje con el modelo, devolviendo JSON.
4. **Responde** en modo chat con el FAQ filtrado, historial y metricas de tokens.

El enunciado completo, con los criterios de aceptacion, esta en el apartado
"Práctica" del recurso del Sprint 05.

---

## Requisitos

- Python 3.10 o superior
- Una clave de [Google AI Studio](https://aistudio.google.com/)

## Puesta en marcha

**Linux / macOS:**

\`\`\`bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env        # y edita tu clave dentro
python main.py
\`\`\`

**Windows (PowerShell):**

\`\`\`powershell
python -m venv .venv
.\\.venv\\Scripts\\Activate.ps1
pip install -r requirements.txt
copy .env.example .env
python main.py
\`\`\`

Sin \`.env\`, \`gemini_auth.py\` te pedira la clave con \`getpass\` al ejecutar.

---

## Orden recomendado

### Fase 1 - Validacion y clasificacion

- [ ] 1. \`validators.py\` -> \`validar_consulta()\`
- [ ] 2. \`prompts.py\` -> \`build_clasificacion_prompt()\`
- [ ] 3. \`logic.py\` -> \`parsear_clasificacion()\`
- [ ] 4. \`logic.py\` -> \`clasificar_consulta()\`
- [ ] 5. \`python main.py\` -> la demo 1 muestra [OK] / [ERROR], no [PENDIENTE]

### Fase 2 - Chat con contexto

- [ ] 6. \`context.py\` -> \`seleccionar_faq()\`
- [ ] 7. \`prompts.py\` -> \`build_perfil_block\`, \`build_faq_block\`, \`build_historial_block\`, \`build_chat_prompt\`
- [ ] 8. \`state.py\` -> \`append_user\`, \`append_model\`, \`ultimos_n\`
- [ ] 9. \`logic.py\` -> \`responder_chat()\`
- [ ] 10. \`python main.py\` -> demo 2 completa, con metricas y memoria del nombre

### Ficheros que NO hay que modificar

\`main.py\`, \`config.py\`, \`gemini_auth.py\`, \`gemini_client.py\`, \`data/*.json\`

### Sin prints

En \`logic.py\`, \`prompts.py\`, \`validators.py\`, \`context.py\` y \`state.py\` no va
ningun \`print\`. Para ver resultados se ejecuta \`main.py\`, que ya imprime.

---

## Quien importa a quien

\`\`\`text
main   ->  logic, context, state
logic  ->  validators, prompts, context, state, gemini_client, config
prompts, validators, context  ->  config     (nunca logic ni main)
\`\`\`

## Entrega

Repositorio propio con \`main\` estable, \`develop\` para integrar y una rama por
bloque (\`feature/validacion-y-clasificacion\`, \`feature/chat-con-contexto\`).
Commits pequenos y con mensaje claro. **Nunca** subas \`.env\` ni \`.venv/\`.
