import streamlit as st
import pandas as pd
import graphviz

def app():
    st.title("1. Introducción y Fundamentos PMBOK®")
    st.markdown("---")

    # Organizamos en 5 Pestañas para cubrir TODO sin desorden
    tab1, tab2, tab3, tab4, tab5 = st.tabs([
        "📘 Fundamentos", 
        "🚀 Contexto e Inicio", 
        "🧩 Estructura y Procesos", 
        "⚖️ Ética y Video",
        "📝 EXAMEN CERTIFICACIÓN"
    ])

    # --- TAB 1: FUNDAMENTOS TEÓRICOS (Lo que extrañabas) ---
    with tab1:
        st.header("Vocabulario Esencial")
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.info("📌 **¿Qué es un Proyecto?**")
            st.write("Es un esfuerzo **temporal** que se lleva a cabo para crear un producto, servicio o resultado **único**.")
            st.markdown("""
            *Claves:*
            - **Temporal:** Tiene inicio y fin definidos.
            - **Único:** Nunca se ha hecho exactamente igual antes (diferente terreno, diseño, equipo).
            - **Impulso:** Impulsa el cambio en la organización.
            """)
            
        with col2:
            st.warning("🔄 **Proyecto vs. Operación**")
            st.write("No confundir. Para el examen, debes saber distinguirlos:")
            st.markdown("""
            | Característica | Proyecto (Construir el Puente) | Operación (Mantener el Puente) |
            | :--- | :--- | :--- |
            | **Duración** | Temporal (Termina cuando se entrega) | Continua (No termina, es repetitiva) |
            | **Objetivo** | Crear algo nuevo | Mantener el negocio funcionando |
            | **Resultado** | Único | Estándar / Repetitivo |
            """)

        st.divider()
        st.subheader("Dirección Organizacional de Proyectos (OPM)")
        st.write("Es el marco estratégico que une todo. Se compone de:")
        
        c1, c2, c3 = st.columns(3)
        with c1:
            st.metric("Portafolio", "Estratégico", "Valor")
            st.caption("¿Estamos haciendo los proyectos correctos?")
        with c2:
            st.metric("Programa", "Sinergia", "Beneficios")
            st.caption("Gestionar un grupo de proyectos coordinados.")
        with c3:
            st.metric("Proyecto", "Entregables", "Producto")
            st.caption("Hacer el trabajo bien hecho.")

    # --- TAB 2: CONTEXTO (Visual) ---
    with tab2:
        st.header("¿Por qué nacen los proyectos?")
        st.write("Los proyectos surgen como respuesta a factores específicos (Factores de Iniciación).")
        
        col_graf, col_texto = st.columns([1, 1])
        
        with col_graf:
            st.subheader("Flujo de Iniciación")
            # Diagrama visual
            graph = graphviz.Digraph()
            graph.attr(rankdir='TB')
            graph.node('A', 'Necesidad / Oportunidad')
            graph.node('B', 'Business Case (Caso de Negocio)')
            graph.node('C', 'Plan de Gestión de Beneficios')
            graph.node('D', 'ACTA DE CONSTITUCIÓN')
            
            graph.edge('A', 'B')
            graph.edge('B', 'C')
            graph.edge('C', 'D', label=' Autorización')
            
            st.graphviz_chart(graph)
            
        with col_texto:
            st.subheader("4 Categorías de Factores")
            with st.expander("1. Cumplir Requisitos (Legal/Social)"):
                st.write("Ej: Nueva norma sismorresistente obliga a reforzar estructura.")
            with st.expander("2. Satisfacer Interesados"):
                st.write("Ej: Una comunidad solicita una vía de acceso.")
            with st.expander("3. Crear/Mejorar Productos"):
                st.write("Ej: Nueva tecnología para reducir consumo de cemento.")
            with st.expander("4. Estrategia de Negocio"):
                st.write("Ej: La empresa decide expandirse a otra ciudad.")

    # --- TAB 3: ESTRUCTURA (Matriz y Ciclos) ---
    with tab3:
        st.header("La 'Tabla Periódica' del PMP")
        st.write("Relación entre Grupos de Procesos y Áreas de Conocimiento.")

        # Matriz Completa
        data = {
            "Área": [
                "4. Integración", "5. Alcance", "6. Cronograma", "7. Costos", 
                "8. Calidad", "9. Recursos", "10. Comunicaciones", "11. Riesgos", 
                "12. Adquisiciones", "13. Interesados"
            ],
            "Inicio": ["Acta Constitución", "---", "---", "---", "---", "---", "---", "---", "---", "Identificar Interesados"],
            "Planificación": ["Plan Dirección", "WBS/Requisitos", "Cronograma", "Presupuesto", "Plan Calidad", "Plan Recursos", "Plan Comunic.", "Plan Riesgos", "Plan Compras", "Plan Involucram."],
            "Ejecución": ["Dirigir Trabajo", "---", "---", "---", "Gestionar Calidad", "Adquirir Equipo", "Gestionar Comunic.", "Implementar Respuestas", "Contratar", "Gestionar Participación"],
            "Monitoreo": ["Control Cambios", "Validar Alcance", "Control Cronograma", "Control Costos", "Control Calidad", "Control Recursos", "Monitorear", "Monitorear", "Control Compras", "Monitorear"],
            "Cierre": ["Cerrar Fase/Proy", "---", "---", "---", "---", "---", "---", "---", "---", "---"]
        }
        df = pd.DataFrame(data)
        st.dataframe(df, use_container_width=True)
        
        st.info("💡 **Dato Examen:** Fíjate que solo 'Integración' tiene procesos en las 5 columnas (Inicio a Cierre).")

    # --- TAB 4: ÉTICA Y VIDEO (Multimedia) ---
    with tab4:
        st.header("Código de Ética y Conducta Profesional")
        st.markdown("Para un PMP, la ética no es opcional. Se basa en 4 valores:")
        
        c1, c2, c3, c4 = st.columns(4)
        c1.metric("Responsabilidad", "Ownership")
        c2.metric("Respeto", "Dignidad")
        c3.metric("Imparcialidad", "Sin sesgos")
        c4.metric("Honestidad", "Verdad")
        
        st.divider()
        
        # --- SECCIÓN DE VIDEO ---
        st.subheader("🎥 Material de Apoyo Multimedia")
        st.write("Aquí puedes ver una explicación rápida sobre la certificación PMP.")
        
        # Puedes poner un link de YouTube real aquí.
        # Por ahora puse uno oficial del PMI como ejemplo.
        st.video("https://youtu.be/RcuYfGGVxEU?si=cwAdV5UnfofP5bFX") 
        
        st.caption("Si tienes un video propio o una clase grabada, solo pega la ruta del archivo o el link de YouTube en el código.")

    # --- TAB 5: EXAMEN DE CERTIFICACIÓN (Validación) ---
    with tab5:
        st.header("📝 Simulador de Examen PMP® - Capítulo 1")
        st.markdown("Responde pensando como el PMI (Estándar Global), no solo con tu experiencia local.")
        
        with st.form("quiz_cap1_final"):
            # Pregunta 1: Ética
            st.write("**1. Un director de proyecto descubre un error en los planos estructurales que, aunque cumple la norma mínima, podría causar grietas estéticas en 2 años. Arreglarlo cuesta dinero y tiempo. ¿Qué debe hacer según el código de ética?**")
            p1 = st.radio("Selecciona:", 
                ["A. No decir nada, ya que cumple la norma mínima y el presupuesto es sagrado.",
                 "B. Informar a los interesados sobre el riesgo y proponer opciones, priorizando la honestidad.",
                 "C. Arreglarlo usando la reserva de gestión sin decirle a nadie."], key="p1")
            
            # Pregunta 2: Portafolio vs Programa
            st.write("**2. Una empresa constructora tiene un grupo de proyectos (Vía Norte, Vía Sur, Puente Oeste) gestionados de forma coordinada para compartir maquinaria y reducir costos. ¿Esto es un...?**")
            p2 = st.radio("Selecciona:", ["A. Portafolio", "B. Programa", "C. Proyecto Gigante"], key="p2")

            # Pregunta 3: Ciclo de Vida
            st.write("**3. Estás en la fase de Ejecución de un colegio. El cliente pide cambiar el material del piso. ¿Cómo se comporta el costo del cambio en este momento comparado con el inicio?**")
            p3 = st.radio("Selecciona:", ["A. El costo es más bajo ahora.", "B. El costo es igual.", "C. El costo es mucho más alto ahora."], key="p3")

            # Pregunta 4: Inicio
            st.write("**4. Te nombran director de proyecto verbalmente, pero aún no se ha firmado el Acta de Constitución. El patrocinador te exige contratar excavadoras ya. ¿Qué haces?**")
            p4 = st.radio("Selecciona:", ["A. Contratarlas para mostrar proactividad.", "B. Explicar que sin Acta no tienes autoridad para gastar recursos.", "C. Pedir prestado dinero de otro proyecto."], key="p4")

            submit = st.form_submit_button("Calificar Examen")
            
            if submit:
                score = 0
                
                # R1
                if p1.startswith("B"):
                    st.success("✅ 1. Correcto. (Honestidad). Un PMP siempre informa los riesgos y permite tomar decisiones informadas.")
                    score +=1
                else:
                    st.error("❌ 1. Incorrecto. Ocultar información viola el valor de Honestidad.")

                # R2
                if p2 == "B. Programa":
                    st.success("✅ 2. Correcto. La palabra clave es 'Sinergia' y 'Coordinada'.")
                    score +=1
                else:
                    st.error("❌ 2. Incorrecto. Portafolio es estrategia; Programa es gestión coordinada.")

                # R3
                if p3.startswith("C"):
                    st.success("✅ 3. Correcto. A medida que avanza el tiempo, el costo de los cambios sube drásticamente.")
                    score +=1
                else:
                    st.error("❌ 3. Incorrecto. Al inicio cambiar es barato (papel); en ejecución es caro (demoler).")

                # R4
                if p4.startswith("B"):
                    st.success("✅ 4. Correcto. 'No Charter, No Project'. Sin acta no tienes autoridad financiera.")
                    score +=1
                else:
                    st.error("❌ 4. Incorrecto. Gastar sin autoridad es un riesgo grave.")
                
                st.metric("Tu Calificación:", f"{score}/4")
                if score == 4:
                    st.balloons()