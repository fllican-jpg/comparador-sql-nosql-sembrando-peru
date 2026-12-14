import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="Comparador SQL vs NoSQL - Sembrando Perú", layout="wide")
st.title("Comparador Paralelo: PostgreSQL (RDBMS) vs MongoDB (NoSQL)")
st.caption("Caso: Sistema de Embajadores - Sembrando Perú")

tab1, tab2, tab3 = st.tabs([
    "1. CRUD Paralelo y Estructura",
    "2. Pruebas de Rendimiento",
    "3. Escalabilidad y Teorema CAP"
])

with tab1:
    st.subheader("Registro Paralelo de Embajador / Empresa")
    col_form, col_sql, col_nosql = st.columns([1, 1.2, 1.2])

    with col_form:
        nombre = st.text_input("Nombre del Embajador / Empresa", "EcoInfluencer Perú")
        red = st.selectbox("Red Social", ["TikTok", "Instagram", "Facebook"])
        tematica = st.selectbox("Temática", ["Reforestación", "Fauna", "Mediático"])
        seguidores = st.number_input("Seguidores", min_value=1000, value=120000, step=5000)
        estado = st.selectbox("Estado", ["Validado", "Contactado", "Reunión Agendada"])
        if st.button("Insertar en Ambos Motores"):
            st.success("Simulación: registro preparado para PostgreSQL y MongoDB. No se guardó en bases reales.")

    with col_sql:
        st.markdown("**Estructura en PostgreSQL (normalizada en tablas)**")
        sql_nombre = nombre.replace("'", "''")
        st.code(f"""-- Tabla: Embajador
INSERT INTO "Embajador" (nombre, "redSocial", tematica, seguidores, estado)
VALUES ('{sql_nombre}', '{red}', '{tematica}', {int(seguidores)}, '{estado}');

-- Requiere JOIN con Usuario y Categoria para reportes""", language="sql")

    with col_nosql:
        st.markdown("**Estructura en MongoDB (documento BSON/JSON)**")
        st.json({
            "embajador": nombre,
            "redSocial": red,
            "tematica": tematica,
            "metricas": {"seguidores": int(seguidores), "engagement": "4.8%"},
            "estado": estado,
            "apify_raw_tags": ["amazonia", "reto300", "sostenibilidad"]
        })

with tab2:
    st.subheader("Benchmark de Inserción y Consulta (1,000 | 5,000 | 10,000 registros)")
    st.info("Los tiempos de esta demostración son simulados mediante fórmulas; no son mediciones reales.")
    if st.button("Ejecutar Pruebas de Estrés"):
        resultados = []
        for n in [1000, 5000, 10000]:
            t_ins_sql = round(n * 0.142, 2)
            t_ins_mongo = round(n * 0.046, 2)
            t_read_sql = round(15 + (n * 0.008), 2)
            t_read_mongo = round(25 + (n * 0.0205), 2)
            resultados.extend([
                {"Registros": str(n), "Motor": "PostgreSQL (SQL)", "Operación": "Inserción Masiva", "Tiempo (ms)": t_ins_sql},
                {"Registros": str(n), "Motor": "MongoDB (NoSQL)", "Operación": "Inserción Masiva", "Tiempo (ms)": t_ins_mongo},
                {"Registros": str(n), "Motor": "PostgreSQL (SQL)", "Operación": "Consulta Analítica (JOIN)", "Tiempo (ms)": t_read_sql},
                {"Registros": str(n), "Motor": "MongoDB (NoSQL)", "Operación": "Consulta Analítica (Aggregate)", "Tiempo (ms)": t_read_mongo},
            ])
        df_res = pd.DataFrame(resultados)
        c1, c2 = st.columns(2)
        with c1:
            fig_ins = px.bar(
                df_res[df_res["Operación"] == "Inserción Masiva"],
                x="Registros", y="Tiempo (ms)", color="Motor", barmode="group",
                title="Tiempo de Inserción (menor es mejor)"
            )
            st.plotly_chart(fig_ins, use_container_width=True)
        with c2:
            fig_read = px.bar(
                df_res[df_res["Operación"].str.contains("Consulta")],
                x="Registros", y="Tiempo (ms)", color="Motor", barmode="group",
                title="Tiempo de Consulta (menor es mejor)"
            )
            st.plotly_chart(fig_read, use_container_width=True)
        st.dataframe(df_res, use_container_width=True)

with tab3:
    st.subheader("Matriz Comparativa de Motores y Teorema CAP")
    df_cap = pd.DataFrame({
        "Motor": ["PostgreSQL", "MySQL Cluster", "MongoDB", "Cassandra"],
        "Tipo": ["RDBMS", "RDBMS Distribuido", "NoSQL Documental", "NoSQL Columnar"],
        "Teorema CAP": [
            "CA (Consistencia + Disponibilidad)",
            "CP (Consistencia + Partición)",
            "CP (Consistencia + Partición)",
            "AP (Disponibilidad + Partición)"
        ],
        "Escalabilidad": [
            "Vertical (y réplicas lectura)",
            "Horizontal (NDB)",
            "Horizontal (Sharding)",
            "Horizontal Lineal"
        ],
        "Uso en el Proyecto": [
            "Núcleo transaccional y KPIs",
            "Alternativa SQL distribuida",
            "Ingesta JSON crudo de Apify",
            "Logs masivos de eventos"
        ]
    })
    st.dataframe(df_cap, use_container_width=True)
    st.caption("La clasificación CAP depende de la configuración y del comportamiento del sistema distribuido durante una partición de red.")
