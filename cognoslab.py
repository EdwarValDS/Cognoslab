import streamlit as st

st.set_page_config(page_title="Cognos Lab", page_icon="🧪", layout="centered")

# -------------------------------
# ESTILOS PERSONALIZADOS
# -------------------------------
st.markdown("""
<style>
/* Títulos */
h1, h2 {
    text-align: center;
    font-family: 'Segoe UI', sans-serif;
}

/* Contenedor de botones */
.button-container {
    display: flex;
    justify-content: center;
    gap: 40px;
    margin-top: 40px;
}

/* Botones personalizados */
div.stButton > button {
    background-color: #4BB3FD; /* azul claro */
    color: white;
    border-radius: 12px;
    border: none;
    padding: 14px 26px;
    font-size: 18px;
    font-weight: 600;
    transition: 0.2s ease-in-out;
}

div.stButton > button:hover {
    background-color: #1D9DF7;
    transform: scale(1.05);
}
</style>
""", unsafe_allow_html=True)

# -------------------------------
# NAVEGACIÓN
# -------------------------------
if "page" not in st.session_state:
    st.session_state.page = "home"

def go_to(page):
    st.session_state.page = page

# ============================================================
# =======================  HOME  =============================
# ============================================================
if st.session_state.page == "home":

    colA, colB, colC = st.columns([1, 2, 1])  # columnas centradas

    with colB:
        st.image("./Logocognoslab.png", width=300)


    st.markdown("<h1 style='text-align: center; margin-top: 18px;'>Cognos Lab</h1>", unsafe_allow_html=True)

    # colC vacío para centrar mejor el conjunto

    st.markdown("<h2 style='text-align:center;'>Selecciona una opción para continuar</h2>", unsafe_allow_html=True)

    # Contenedor para centrar los botones
    st.markdown("<div class='button-container'>", unsafe_allow_html=True)

    col1, col2, col3 = st.columns(3)

    with col1:
        if st.button("Soy un nuevo usuario"):
            go_to("nuevo_usuario")

    with col2:
        if st.button("IA de enseñanza"):
            go_to("ia")

    with col3:
        if st.button("Módulos interactivos"):
            go_to("simulacion")

    st.markdown("</div>", unsafe_allow_html=True)


# ============================================================
# =======================  NUEVO USUARIO  =====================
# ============================================================
if st.session_state.page == "nuevo_usuario":

    

    st.title("Perfilamiento Inteligente")

    # --- Navegación interna del formulario ---
    if "step" not in st.session_state:
        st.session_state.step = 1

    def next_step():
        st.session_state.step += 1

    def prev_step():
        st.session_state.step -= 1

    def reset_all():
        st.session_state.step = 1


    # ------------------- PASO 1 -------------------
    if st.session_state.step == 1:
        st.header("1️ Selecciona tu rol")

        tipo_usuario = st.selectbox(
            "¿Cuál es tu rol principal?",
            ["Comercial", "Administrativo", "Clínico", "Docente"]
        )

        st.session_state.tipo_usuario = tipo_usuario

        if st.button("Siguiente ➜"):
            next_step()

        if st.button("⬅ Volver al inicio"):
            go_to("home")


    # ------------------- PASO 2 -------------------
    elif st.session_state.step == 2:
        st.header("2️⃣ Conozcamos tu forma de aprender")

        st.write("Responde estas preguntas para identificar tu estilo de aprendizaje:")

        # Preguntas con listas desplegables
        p1 = st.selectbox(
            "1. Cuando necesitas entender un procedimiento nuevo, ¿qué prefieres?",
            [
                "",
                "Ver un ejemplo en video o imagen",
                "Escuchar una explicación",
                "Intentar hacerlo directamente",
                "Leer un instructivo"
            ],
            key="p1"
        )

        p2 = st.selectbox(
            "2. En capacitaciones, ¿ qué te ayuda más a aprender?",
            [
                "",
                "Diapositivas, ejemplos visuales",
                "Escuchar historias o explicaciones",
                "Realizar actividades prácticas",
                "Tener material escrito para revisar"
            ],
            key="p2"
        )

        p3 = st.selectbox(
            "3. Cuando tienes dudas, ¿qué haces primero?",
            [
                "",
                "Busco una imagen, diagrama o video",
                "Pido que me lo expliquen",
                "Lo pruebo por mi cuenta",
                "Busco el documento o manual"
            ],
            key="p3"
        )

        # Evitar que avance si falta una respuesta
        if p1 == "" or p2 == "" or p3 == "":
            st.warning("Debes responder las 3 preguntas antes de continuar.")
            st.button("Siguiente ➜", disabled=True)

        else:
            # Cálculo de estilo
            estilo_scores = {
                "Visual": 0,
                "Auditivo": 0,
                "Kinestésico": 0,
                "Lectura/Escritura": 0
            }

            def sumar_puntaje(respuesta):
                r = respuesta.lower()
                if "imagen" in r or "video" in r or "visual" in r:
                    estilo_scores["Visual"] += 1
                elif "explicación" in r or "escuchar" in r:
                    estilo_scores["Auditivo"] += 1
                elif "hacer" in r or "práctic" in r or "intentar" in r:
                    estilo_scores["Kinestésico"] += 1
                elif "leer" in r or "escrito" in r or "manual" in r:
                    estilo_scores["Lectura/Escritura"] += 1

            sumar_puntaje(p1)
            sumar_puntaje(p2)
            sumar_puntaje(p3)

            if st.button("Siguiente ➜"):
                estilo_final = max(estilo_scores, key=estilo_scores.get)
                st.session_state.estilo = estilo_final
                next_step()

        if st.button("⬅ Volver"):
            prev_step()


    # ------------------- PASO 3 -------------------
    elif st.session_state.step == 3:
        st.header("3️⃣ Selecciona tus intereses")

        opciones_interes = {
            "Comercial": ["Técnicas de venta", "Experiencia del usuario", "Herramientas digitales", "Gestión de clientes"],
            "Administrativo": ["Optimización de procesos", "Indicadores y métricas", "Automatización", "Gestión documental"],
            "Clínico": ["Protocolos asistenciales", "Atención centrada en el paciente", "Seguridad del paciente", "Historia clínica"],
            "Docente": ["Pedagogía", "Evaluación por competencias", "Diseño instruccional", "Educación digital"],
        }

        intereses = st.multiselect(
            "¿Qué temas te gustaría fortalecer?",
            opciones_interes[st.session_state.tipo_usuario]
        )

        st.session_state.intereses = intereses

        if st.button("Mostrar resultados"):
            next_step()

        if st.button("⬅ Volver"):
            prev_step()


    elif st.session_state.step == 4:
        st.header("🎯 Resultado de tu perfilamiento")

        st.subheader("Tipo de usuario")
        st.write(st.session_state.tipo_usuario)

        st.subheader("🧠 Estilo de aprendizaje ideal")
        st.write(st.session_state.estilo)

        st.subheader("⭐ Tus intereses principales")
        if len(st.session_state.intereses) > 0:
            for i in st.session_state.intereses:
                st.write(f"- {i}")
        else:
            st.write("No seleccionaste intereses.")

        # -------------------------------
        # 🔵 RUTAS DE APRENDIZAJE SEGÚN PERFIL
        # -------------------------------
        st.subheader("📚 Ruta de aprendizaje sugerida")

        tipo = st.session_state.tipo_usuario

        if tipo == "Clínico":
            st.markdown("""
            ### 🩺 Ruta Clínica
            **Nivel 1 – Fundamentos**
            - Seguridad del paciente  
            - Bioseguridad  
            - Comunicación empática con el paciente  

            **Nivel 2 – Profundización**
            - Protocolo de triage  
            - Coordinación clínica–administrativa  
            - Historia clínica digital (HCE)  

            **Nivel 3 – Avanzado**
            - Toma de decisiones clínicas  
            - Continuidad del cuidado  
            - Gestión de eventos adversos  
            """)

        elif tipo == "Administrativo":
            st.markdown("""
            ### 🗂️ Ruta Administrativa
            **Nivel 1 – Fundamentos**
            - Procesos operativos en salud  
            - Indicadores de gestión  
            - Excel aplicado a la salud  

            **Nivel 2 – Profundización**
            - Power BI para analítica  
            - Gestión documental y flujos  
            - Mejora continua (Lean)  

            **Nivel 3 – Avanzado**
            - Optimización del egreso hospitalario  
            - Gestión de riesgos operativos  
            - Automatización de procesos (RPA)  
            """)

        elif tipo == "Comercial":
            st.markdown("""
            ### 💼 Ruta Comercial
            **Nivel 1 – Fundamentos**
            - Fundamentos de experiencia del usuario (CX)  
            - Comunicación efectiva  
            - Habilidades de relacionamiento  

            **Nivel 2 – Profundización**
            - Técnicas de venta consultiva  
            - Manejo de objeciones  
            - Fidelización de usuarios  

            **Nivel 3 – Avanzado**
            - Analítica comercial  
            - Gestión de portafolio  
            - Diseño de soluciones centradas en el usuario  
            """)

        else:  # Educativo
            st.markdown("""
            ### 📘 Ruta Educativa
            **Nivel 1 – Fundamentos**
            - Pedagogía aplicada  
            - Diseño de contenidos  
            - Uso de TIC en educación  

            **Nivel 2 – Profundización**
            - Diseño instruccional  
            - Evaluación por competencias  
            - Gamificación  

            **Nivel 3 – Avanzado**
            - Analítica del aprendizaje  
            - Modelos educativos centrados en el usuario  
            - Nuevas metodologías educativas  
            """)

        # -------------------------------
        # BOTONES
        # -------------------------------
        if st.button("🔄 Reiniciar"):
            reset_all()

        if st.button("⬅ Volver al inicio"):
            go_to("home")

# ============================================================
# =======================  IA DE APRENDIZAJE  =====================
# ============================================================


if st.session_state.page == "ia":

    st.title("Chat Formativo – Ejemplo de Flujo Específico")
    st.write("Tema: *Lavado de manos clínico (OMS)*")

    # -----------------------------------------
    # Inicialización del estado
    # -----------------------------------------
    if "step" not in st.session_state:
        st.session_state.step = 1

    if "history" not in st.session_state:
        st.session_state.history = []

    # Control para evitar duplicación de mensajes
    if "last_step_rendered" not in st.session_state:
        st.session_state.last_step_rendered = None


    def add_message(role, text):
        st.session_state.history.append({"role": role, "text": text})


    # -----------------------------------------
    # Mostrar historial
    # -----------------------------------------
    for msg in st.session_state.history:
        st.chat_message(msg["role"]).write(msg["text"])


    # -----------------------------------------
    # FLUJO
    # -----------------------------------------

    # ---- PASO 1 ----
    if st.session_state.step == 1:

        # solo agrega el mensaje una vez
        if st.session_state.last_step_rendered != 1:
            add_message("assistant",
                "Hola 👋 Hoy aprenderemos rápidamente sobre el *lavado de manos clínico*.\n\n"
                "¿Quieres saber **cuándo** se debe realizar según la OMS?"
            )
            st.session_state.last_step_rendered = 1
            st.rerun()

        col1, col2 = st.columns(2)
        with col1:
            if st.button("Sí, quiero saber"):
                add_message("user", "Sí, quiero saber cuándo se realiza.")
                st.session_state.step = 2
                st.rerun()

        with col2:
            if st.button("No, otro momento"):
                add_message("user", "No, otro momento.")
                add_message("assistant", "Perfecto, cuando estés listo volveré a ayudarte 😊")
                st.session_state.step = 99
                st.rerun()


    # ---- PASO 2 ----
    elif st.session_state.step == 2:

        if st.session_state.last_step_rendered != 2:
            add_message("assistant",
                "Perfecto. Los *5 momentos de la OMS* para higiene de manos son:\n\n"
                "1️⃣ Antes de tocar al paciente\n"

                "2️⃣ Antes de realizar una tarea aséptica\n"

                "3️⃣ Después del riesgo de exposición a fluidos\n"

                "4️⃣ Después de tocar al paciente\n"

                "5️⃣ Después del contacto con el entorno del paciente\n\n"

                "¿Quieres ver un *ejemplo práctico*?"
            )
            st.session_state.last_step_rendered = 2
            st.rerun()

        if st.button("Sí, dame un ejemplo"):
            add_message("user", "Sí, dame un ejemplo práctico.")
            st.session_state.step = 3
            st.rerun()

        if st.button("No, continuar sin ejemplo"):
            add_message("user", "No, continuar sin ejemplo.")
            st.session_state.step = 4
            st.rerun()


    # ---- PASO 3 ----
    elif st.session_state.step == 3:

        if st.session_state.last_step_rendered != 3:
            add_message("assistant",
                "Ejemplo práctico:\n\n"
                "**Momento 2 – Antes de una tarea aséptica:**\n"
                "Si vas a canalizar una vena, debes realizar higiene de manos antes de manipular el material.\n\n"
                "¿Quieres aprender **cómo** debe hacerse el lavado correctamente?"
            )
            st.session_state.last_step_rendered = 3
            st.rerun()

        if st.button("Sí, muéstrame el procedimiento"):
            add_message("user", "Sí, muéstrame el procedimiento.")
            st.session_state.step = 4
            st.rerun()


    # ---- PASO 4 ----
    elif st.session_state.step == 4:

        if st.session_state.last_step_rendered != 4:
            add_message("assistant",
                "Procedimiento paso a paso (20-30 segundos):\n\n"
                "🧼 1. Mojar las manos\n"
                "🧼 2. Aplicar jabón\n"
                "🧼 3. Frotar palma con palma\n"
                "🧼 4. Frotar entre los dedos\n"
                "🧼 5. Frotar dorso\n"
                "🧼 6. Frotar pulgares\n"
                "🧼 7. Frotar puntas de los dedos\n"
                "🧼 8. Enjuagar\n"
                "🧼 9. Secar\n\n"
                "¿Quieres una autoevaluación rápida?"
            )
            st.session_state.last_step_rendered = 4
            st.rerun()

        if st.button("Sí, quiero autoevaluación"):
            add_message("user", "Sí, quiero autoevaluación.")
            st.session_state.step = 5
            st.rerun()

        if st.button("No, finalizar"):
            add_message("user", "No, finalizar.")
            st.session_state.step = 99
            st.rerun()


    # ---- PASO 5 ----
    elif st.session_state.step == 5:

        if st.session_state.last_step_rendered != 5:
            add_message("assistant",
                "Pregunta rápida:\n\n"
                "**¿Cuál de estos NO es un momento de la OMS?**"
            )
            st.session_state.last_step_rendered = 5
            st.rerun()

        if st.button("Antes de tocar al paciente"):
            add_message("user", "Antes de tocar al paciente")
            add_message("assistant", "Correcto ✔ Ese sí es un momento válido.")
            st.session_state.step = 6
            st.rerun()

        if st.button("Después de comer"):
            add_message("user", "Después de comer")
            add_message("assistant", "¡Exacto! Ese NO es un momento de la OMS. Bien hecho.")
            st.session_state.step = 6
            st.rerun()


    # ---- PASO 6 ----
    elif st.session_state.step == 6:

        if st.session_state.last_step_rendered != 6:
            add_message("assistant",
                "Muy bien 👏 Has completado el aprendizaje.\n\n¿Quieres volver al inicio o terminar?"
            )
            st.session_state.last_step_rendered = 6
            st.rerun()

        if st.button("Volver al inicio"):
            st.session_state.step = 1
            st.session_state.history = []
            st.session_state.last_step_rendered = None
            st.rerun()

        if st.button("Terminar"):
            st.session_state.step = 99
            st.rerun()


    # ---- FIN ----
    elif st.session_state.step == 99:
        st.chat_message("assistant").write("Gracias por usar este chat formativo. ¡Hasta pronto! 👋")

# ================================================
#  PÁGINA: MÓDULOS INTERACTIVOS / SIMULACIÓN
# ================================================

if st.session_state.page == "simulacion":

    st.title("🧪 Simulación Interactiva – Caso Clínico Guiado")
    st.write("Escenario: *Paciente llega a urgencias con dolor torácico*")

    # -----------------------------------------
    # Inicialización del estado
    # -----------------------------------------
    if "step" not in st.session_state:
        st.session_state.step = 1

    if "history" not in st.session_state:
        st.session_state.history = []

    if "last_step_rendered" not in st.session_state:
        st.session_state.last_step_rendered = None

    def add_message(role, text):
        st.session_state.history.append({"role": role, "text": text})


    # -----------------------------------------
    # Mostrar historial
    # -----------------------------------------
    for msg in st.session_state.history:
        st.chat_message(msg["role"]).write(msg["text"])


    # -----------------------------------------
    # FLUJO DE SIMULACIÓN – PASO A PASO
    # -----------------------------------------

    # ---- PASO 1: Presentación del caso ----
    if st.session_state.step == 1:

        if st.session_state.last_step_rendered != 1:
            add_message("assistant",
                "👨‍⚕️ *Inicia la simulación.*\n\n"
                "Un hombre de 58 años llega a urgencias con **dolor en el pecho** desde hace 20 minutos.\n"
                "Está sudoroso y ansioso.\n\n"
                "Como primer respondiente, ¿qué harías primero?"
            )
            st.session_state.last_step_rendered = 1
            st.rerun()

        if st.button("Evaluar signos vitales"):
            add_message("user", "Evaluar signos vitales.")
            st.session_state.step = 2
            st.rerun()

        if st.button("Preguntar detalles del dolor"):
            add_message("user", "Preguntar detalles del dolor.")
            st.session_state.step = 3
            st.rerun()


    # ---- PASO 2: Elegiste signos vitales ----
    elif st.session_state.step == 2:

        if st.session_state.last_step_rendered != 2:
            add_message("assistant",
                "🩺 Tomas los signos vitales:\n"
                "- FC: 112\n"
                "- FR: 22\n"
                "- TA: 150/95\n"
                "- SatO2: 92%\n\n"
                "¿Qué acción corresponde ahora?"
            )
            st.session_state.last_step_rendered = 2
            st.rerun()

        if st.button("Administrar oxígeno"):
            add_message("user", "Administrar oxígeno.")
            st.session_state.step = 4
            st.rerun()

        if st.button("Llamar al médico"):
            add_message("user", "Llamar al médico.")
            st.session_state.step = 5
            st.rerun()


    # ---- PASO 3: Elegiste preguntar por el dolor ----
    elif st.session_state.step == 3:

        if st.session_state.last_step_rendered != 3:
            add_message("assistant",
                "📋 El paciente indica:\n"
                "“Es un dolor opresivo, como si tuviera un peso encima. Empezó mientras subía escaleras.”\n\n"
                "¿Qué haces ahora?"
            )
            st.session_state.last_step_rendered = 3
            st.rerun()

        if st.button("Evaluar signos vitales ahora"):
            add_message("user", "Evaluar signos vitales ahora.")
            st.session_state.step = 2
            st.rerun()

        if st.button("Clasificar como posible dolor muscular"):
            add_message("user", "Clasificar como posible dolor muscular.")
            add_message("assistant",
                "⚠️ **Incorrecto.** Con estos síntomas, NUNCA se debe clasificar como muscular sin descartar un infarto.\n"
                "Volvamos al flujo."
            )
            st.session_state.step = 2
            st.rerun()


    # ---- PASO 4: Administrar oxígeno ----
    elif st.session_state.step == 4:

        if st.session_state.last_step_rendered != 4:
            add_message("assistant",
                "💨 Colocas oxígeno por cánula nasal.\n"
                "La SatO2 mejora a 95%.\n\n"
                "¿Qué sigue?"
            )
            st.session_state.last_step_rendered = 4
            st.rerun()

        if st.button("Solicitar ECG urgente"):
            add_message("user", "Solicitar ECG urgente.")
            st.session_state.step = 6
            st.rerun()

        if st.button("Dar alta porque ya mejoró"):
            add_message("user", "Dar alta porque ya mejoró.")
            add_message("assistant", "❌ **Incorrecto.** El paciente sigue en riesgo.")
            st.session_state.step = 6
            st.rerun()


    # ---- PASO 5: Llamar al médico ----
    elif st.session_state.step == 5:

        if st.session_state.last_step_rendered != 5:
            add_message("assistant",
                "📞 Informas al médico. Te pide **ECG inmediato**.\n\n"
                "¿Qué haces?"
            )
            st.session_state.last_step_rendered = 5
            st.rerun()

        if st.button("Realizar el ECG"):
            add_message("user", "Realizar el ECG.")
            st.session_state.step = 6
            st.rerun()


    # ---- PASO 6: Resultado ECG ----
    elif st.session_state.step == 6:

        if st.session_state.last_step_rendered != 6:
            add_message("assistant",
                "🖥 ECG muestra **elevación del ST**.\n\n"
                "¿Qué significa?",)
            st.session_state.last_step_rendered = 6
            st.rerun()

        if st.button("Posible infarto agudo de miocardio"):
            add_message("user", "Posible infarto agudo de miocardio.")
            add_message("assistant", "✔ Correcto. Es un IAM con elevación del ST.")
            st.session_state.step = 7
            st.rerun()

        if st.button("Es normal"):
            add_message("user", "Es normal.")
            add_message("assistant", "❌ Incorrecto. No es normal. Vuelve a intentar.")
            st.rerun()


    # ---- PASO 7: Cierre ----
    elif st.session_state.step == 7:

        if st.session_state.last_step_rendered != 7:
            add_message("assistant",
                "🎉 ¡Bien hecho!\n\n"
                "Has tomado decisiones adecuadas para un paciente con posible IAM.\n"
                "¿Quieres repetir o volver al inicio?"
            )
            st.session_state.last_step_rendered = 7
            st.rerun()

        if st.button("Repetir simulación"):
            st.session_state.step = 1
            st.session_state.history = []
            st.session_state.last_step_rendered = None
            st.rerun()

        if st.button("Volver al inicio"):
            st.session_state.page = "home"
            st.session_state.step = 1
            st.session_state.history = []
            st.session_state.last_step_rendered = None
            st.rerun()


    # ---- FIN ----
    else:
        st.chat_message("assistant").write("Gracias por usar esta simulación. 👋")
