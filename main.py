import streamlit as st

# --- IMPORTACIÓN DE CAPÍTULOS (Iremos creando uno por uno) ---
# Por ahora solo activaremos la Introducción. Los demás los comentaré (#) para que no den error.
import cap_01_intro
# import cap_02_entorno
# import cap_03_rol
# import cap_04_integracion
# ... y así sucesivamente

# Configuración de la Página
st.set_page_config(
    page_title="ENTRENADOR PMO | PMP®",
    page_icon="🏗️",
    layout="wide"
)

# Estilos CSS para que parezca una App de Ingeniería Civil
st.markdown("""
    <style>
    .stApp {background-color: #f0f2f6;}
    h1 {color: #2c3e50;}
    .css-1d391kg {padding-top: 1rem;}
    </style>
    """, unsafe_allow_html=True)

# --- BARRA LATERAL (EL ÍNDICE DEL PMBOK) ---
st.sidebar.image("https://cdn-icons-png.flaticon.com/512/3022/3022289.png", width=80)
st.sidebar.title("Menú de Estudio")
st.sidebar.info("Modo: Predictivo (PMBOK Guide)")

capitulo = st.sidebar.radio(
    "Selecciona el Capítulo:",
    [
        "🏠 Inicio",
        "1. Introducción y Fundamentos",
        "2. El Entorno del Proyecto",
        "3. El Rol del Director",
        "4. Gestión de Integración",
        "5. Gestión del Alcance (WBS)",
        "6. Gestión del Cronograma",
        "7. Gestión de Costos (EVM)",
        "8. Gestión de Calidad",
        "9. Gestión de Recursos",
        "10. Gestión de Comunicaciones",
        "11. Gestión de Riesgos",
        "12. Gestión de Adquisiciones",
        "13. Gestión de Interesados"
    ]
)

# --- NAVEGACIÓN ---
if capitulo == "🏠 Inicio":
    st.title("🏗️ ENTRENADOR PMO: Preparación PMP®")
    st.markdown("""
    **Bienvenida, Alba.** Esta herramienta está diseñada para simular el rigor de los proyectos de infraestructura y construcción.
    
    ### Metodología de Estudio:
    1.  **Conceptos PMBOK:** Resúmenes ejecutivos de la Guía.
    2.  **Contexto Civil:** Ejemplos aplicados a Vías, Colegios y Obras.
    3.  **Simulación:** Calculadoras de Valor Ganado y Curvas S.
    4.  **Examen:** Preguntas situacionales tipo certificación.
    """)
    
    # Barra de progreso global (simulada por ahora)
    st.write("---")
    st.caption("Progreso del Plan de Estudio:")
    st.progress(5)

elif capitulo == "1. Introducción y Fundamentos":
    cap_01_intro.app()

elif capitulo == "2. El Entorno del Proyecto":
    st.warning("🚧 En construcción: Trabajando en Factores Ambientales y OPAs.")
    # cap_02_entorno.app() (Descomentaremos esto cuando creemos el archivo)

else:
    st.info("🏗️ Este módulo está en desarrollo. ¡Sigue estudiando el anterior!")