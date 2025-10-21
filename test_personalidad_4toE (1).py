
# -*- coding: utf-8 -*-
# Streamlit app: Test de Personalidad — 4to E (Prof. Arnold — Cívica)

import streamlit as st
import pandas as pd
import datetime
from io import BytesIO
import os

st.set_page_config(page_title="Test de Personalidad — 4to E", page_icon="🧠", layout="wide")

# -------------------- Estilos (azul moderno) --------------------
st.markdown(
    """
    <style>
    :root {
      --azul: #1e4dd8;
      --azul-osc: #1436a3;
      --azul-claro: #e8efff;
      --borde: #d9e2f3;
      --texto: #0a1a2b;
    }
    .title-wrap {
        display: grid;
        grid-template-columns: auto 1fr auto;
        gap: 16px;
        align-items: center;
        padding: 12px 16px;
        border-radius: 14px;
        background: linear-gradient(135deg, var(--azul), var(--azul-osc));
        color: white;
        border: 1px solid rgba(255,255,255,.25);
        box-shadow: 0 10px 24px rgba(30,77,216,.25);
    }
    .logo, .docente {
        width: 68px; height: 68px; object-fit: cover; border-radius: 12px;
        background: rgba(255,255,255,.15); border: 1px solid rgba(255,255,255,.35);
        padding: 4px;
    }
    .docente { border-radius: 50%; padding: 2px; }
    .pill {
        display: inline-block; padding: 6px 10px; border-radius: 999px; 
        background: rgba(255,255,255,.15); border: 1px solid rgba(255,255,255,.35);
        font-weight: 600;
    }
    .card {
        border: 1px solid var(--borde); border-radius: 16px; padding: 16px; 
        background: white; box-shadow: 0 8px 20px rgba(30,77,216,.08);
    }
    .barra { width: 100%; height: 12px; background: #eef3ff; border: 1px solid var(--borde); border-radius: 999px; overflow: hidden; }
    .barra > div { height: 100%; background: var(--azul); }
    .dim { border: 1px solid var(--borde); border-radius: 14px; padding: 12px; background: #fbfdff; position: relative; }
    .dim .prof-inline { position: absolute; right: 10px; top: 10px; display: flex; align-items: center; gap: 8px;
        background:#fff;border:1px solid var(--borde);border-radius:999px;padding:6px 10px; }
    .prof-inline img { width: 26px; height: 26px; border-radius: 50%; object-fit: cover; }
    .nota { padding:10px 14px;border-left:4px solid var(--azul);background:#f4f8ff;border:1px solid var(--borde);border-radius:12px;margin-top:10px }
    </style>
    """,
    unsafe_allow_html=True
)

# -------------------- Sidebar: Logo / Docente --------------------
st.sidebar.header("Apariencia")
logo_file = st.sidebar.file_uploader("Logo de la I.E. (opcional)", type=["png", "jpg", "jpeg"])
docente_file = st.sidebar.file_uploader("Foto del docente (opcional)", type=["png", "jpg", "jpeg"])

def img_tag(file, cls):
    if file:
        return f'<img class="{cls}" src="data:image/png;base64,{file.getvalue().hex()}" />'

# Utilidad para mostrar imágenes cargadas: convertir a base64 correctamente
import base64
def file_to_base64(file):
    if file is None: return None
    return base64.b64encode(file.getvalue()).decode("utf-8")

logo_b64 = file_to_base64(logo_file)
docente_b64 = file_to_base64(docente_file)

logo_html = f'<img class="logo" src="data:image/*;base64,{logo_b64}"/>' if logo_b64 else '<div class="logo"></div>'
docente_html = f'<img class="docente" src="data:image/*;base64,{docente_b64}"/>' if docente_b64 else '<div class="docente"></div>'

# -------------------- Encabezado --------------------
st.markdown(
    f"""
    <div class="title-wrap">
      {logo_html}
      <div>
        <h2 style="margin:0">Test de Personalidad — 4° de Secundaria (4° E)</h2>
        <div class="pill" style="margin-top:6px;">Prof. Arnold — Cívica • I.E. La Victoria — Pichari, Cusco</div>
      </div>
      {docente_html}
    </div>
    """,
    unsafe_allow_html=True
)

st.markdown(" ")
st.markdown("### Propósito del test")
st.markdown("""Este instrumento busca reflexionar sobre hábitos, valores y formas de participar en la comunidad educativa. 
Al responder, podrás identificar fortalezas y áreas por potenciar en cinco dimensiones: **Responsabilidad**, **Autonomía**, **Filosofía de vida**, **Disciplina** y **Ciudadanía**.
""")
st.markdown('<div class="nota">Escala: 1 = Muy en desacuerdo · 2 = En desacuerdo · 3 = Neutral · 4 = De acuerdo · 5 = Muy de acuerdo.</div>', unsafe_allow_html=True)

# -------------------- Datos del estudiante --------------------
st.markdown("")
with st.container():
    st.markdown('<div class="card">', unsafe_allow_html=True)
    col1, col2, col3 = st.columns([2,1,1])
    with col1:
        nombre = st.text_input("Nombre y apellidos", "")
    with col2:
        seccion = st.selectbox("Sección", ["4to E", "4to A", "4to B", "4to C", "4to D"], index=0)
    with col3:
        fecha = st.date_input("Fecha", value=datetime.date.today())
    st.markdown('</div>', unsafe_allow_html=True)

# -------------------- Preguntas --------------------
DIM = {
    "responsabilidad": {"nombre": "Responsabilidad"},
    "autonomia": {"nombre": "Autonomía"},
    "filosofia": {"nombre": "Filosofía de vida"},
    "disciplina": {"nombre": "Disciplina"},
    "ciudadania": {"nombre": "Ciudadanía"},
}

PREGUNTAS = {
    "responsabilidad": [
        "Entrego mis trabajos a tiempo con buena calidad.",
        "Reviso mis tareas antes de entregarlas.",
        "Planifico mis actividades semanales para evitar atrasos.",
        "Cumplo acuerdos que asumo con el equipo.",
        "Si me equivoco, asumo el error y busco corregirlo.",
    ],
    "autonomia": [
        "Busco información por mi cuenta cuando no entiendo un tema.",
        "Me organizo sin que me lo recuerden constantemente.",
        "Propongo soluciones antes de pedir ayuda.",
        "Soy capaz de priorizar qué hacer primero.",
        "Aprendo de mis errores y ajusto mi plan.",
    ],
    "filosofia": [
        "Tengo claras mis metas personales y académicas.",
        "Mis decisiones reflejan mis valores.",
        "Pienso en el impacto futuro de mis acciones actuales.",
        "Identifico ejemplos o personas que inspiran mi proyecto de vida.",
        "Reflexiono sobre lo que considero correcto y por qué.",
    ],
    "disciplina": [
        "Mantengo horarios o rutinas de estudio.",
        "Evito distracciones cuando debo concentrarme.",
        "Divido tareas grandes en pasos pequeños.",
        "Cumplo lo planeado incluso si no tengo ganas.",
        "Me recupero rápido cuando pierdo el ritmo.",
    ],
    "ciudadania": [
        "Respeto normas y acuerdos de convivencia.",
        "Escucho con respeto opiniones distintas a la mía.",
        "Participo en actividades que benefician al grupo.",
        "Cuido los espacios y recursos compartidos.",
        "Defiendo el trato justo hacia mis compañeros.",
    ],
}

DESC = {
    "responsabilidad": {
        "alta": "Cumples compromisos, cuidas la calidad y anticipas plazos.",
        "media": "Sueles cumplir lo esencial; puedes mejorar consistencia y planificación.",
        "baja": "Te cuesta sostener hábitos y cerrar tareas a tiempo.",
        "causas": "Rutinas de estudio, control del tiempo, claridad de metas y seguimiento.",
    },
    "autonomia": {
        "alta": "Te organizas sin supervisión, buscas recursos y tomas decisiones.",
        "media": "Rindes bien con guía; ante tareas abiertas necesitas estructura adicional.",
        "baja": "Prefieres instrucciones detalladas y acompañamiento constante.",
        "causas": "Confianza, manejo del tiempo y práctica resolviendo problemas por iniciativa propia.",
    },
    "filosofia": {
        "alta": "Tienes valores y metas claros que orientan tus decisiones.",
        "media": "Reconoces valores importantes pero aún estás definiendo prioridades.",
        "baja": "Tus decisiones varían; falta una brújula personal más estable.",
        "causas": "Reflexión personal, diálogo con referentes y experiencias significativas.",
    },
    "disciplina": {
        "alta": "Mantienes hábitos constantes y toleras la incomodidad para lograr objetivos.",
        "media": "Cumples cuando hay motivación; la constancia fluctúa.",
        "baja": "Pospones con frecuencia y te cuesta sostener rutinas.",
        "causas": "Higiene del sueño, gestión de distracciones, metas claras y seguimiento.",
    },
    "ciudadania": {
        "alta": "Participas con respeto, conoces normas y cuidas el bien común.",
        "media": "Respetas reglas básicas; puedes involucrarte más en la comunidad.",
        "baja": "Te cuesta reconocer tu impacto en el entorno y en tus compañeros.",
        "causas": "Convivencia democrática, conocimiento cívico y práctica de participación.",
    },
}

st.markdown("")
tabs = st.tabs([DIM[k]["nombre"] for k in DIM.keys()])
respuestas = {}
for i, clave in enumerate(DIM.keys()):
    with tabs[i]:
        st.markdown(f"#### Sección — {DIM[clave]['nombre']}")
        vals = []
        for j, q in enumerate(PREGUNTAS[clave]):
            val = st.radio(f"{j+1}. {q}", [1,2,3,4,5], horizontal=True, key=f"{clave}_{j}")
            vals.append(val)
        respuestas[clave] = vals

st.markdown("")
comentario = st.text_area("Comentario u opinión (opcional)")

# -------------------- Cálculo & Exportación --------------------
def normaliza(prom):
    # prom viene entre 1..5 -> 0..100
    return round(((prom - 1) / 4) * 100)

def nivel(v):
    if v >= 70: return "Alto"
    if v >= 40: return "Medio"
    return "Bajo"

def interpreta(clave, valor):
    if valor >= 70: return DESC[clave]["alta"]
    if valor >= 40: return DESC[clave]["media"]
    return DESC[clave]["baja"]

def validar():
    if not nombre.strip():
        st.error("Por favor, ingresa tu nombre completo.")
        return False
    for clave in respuestas:
        if any(v is None for v in respuestas[clave]):
            st.error("Faltan respuestas en alguna sección.")
            return False
    return True

colA, colB = st.columns([1,1])
guardar = colA.button("✅ Calcular y Guardar en Excel", use_container_width=True)
descargar_ind = colB.button("⬇️ Descargar mis resultados (.csv)", use_container_width=True)

if guardar or descargar_ind:
    if validar():
        # Calcular puntajes
        puntajes = {}
        for clave in respuestas:
            prom = sum(respuestas[clave]) / len(respuestas[clave])  # 1..5
            puntajes[clave] = normaliza(prom)                       # 0..100
        promedio = round(sum(puntajes.values())/len(puntajes), 1)
        
        # Mostrar resultados
        st.markdown("### Resultados del Test")
        cols = st.columns(5)
        order = list(DIM.keys())
        for idx, clave in enumerate(order):
            with cols[idx]:
                st.markdown(f"**{DIM[clave]['nombre']}**")
                st.markdown(f"{puntajes[clave]}/100 — **{nivel(puntajes[clave])}**")
                st.markdown(f"""
                    <div class="barra"><div style="width:{puntajes[clave]}%"></div></div>
                """, unsafe_allow_html=True)
                st.caption(f"Descripción: {interpreta(clave, puntajes[clave])}")
                st.caption(f"_Posibles causas:_ {DESC[clave]['causas']}")

        # Preparar registro
        registro = {
            "Fecha": pd.Timestamp(fecha).isoformat(),
            "Nombre": nombre.strip(),
            "Sección": seccion,
            "Responsabilidad": puntajes["responsabilidad"],
            "Autonomía": puntajes["autonomia"],
            "Filosofía": puntajes["filosofia"],
            "Disciplina": puntajes["disciplina"],
            "Ciudadanía": puntajes["ciudadania"],
            "Promedio": promedio,
            "Comentario": comentario.replace("\n", " ").strip(),
        }
        df_new = pd.DataFrame([registro])

        if guardar:
            # Guardar / anexar en Excel
            ruta = "resultados_test_4toE.xlsx"
            if os.path.exists(ruta):
                df_exist = pd.read_excel(ruta)
                df_out = pd.concat([df_exist, df_new], ignore_index=True)
            else:
                df_out = df_new.copy()
            with pd.ExcelWriter(ruta, engine="openpyxl") as writer:
                df_out.to_excel(writer, index=False, sheet_name="Resultados")
            st.success("¡Resultados guardados en 'resultados_test_4toE.xlsx'!")

            # Botón para descargar el Excel de toda la clase
            towrite = BytesIO()
            with pd.ExcelWriter(towrite, engine="openpyxl") as writer:
                df_out.to_excel(writer, index=False, sheet_name="Resultados")
            towrite.seek(0)
            st.download_button(
                label="📥 Descargar Excel de la clase",
                data=towrite,
                file_name="resultados_test_4toE.xlsx",
                mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
                use_container_width=True
            )

        if descargar_ind:
            # CSV individual del estudiante
            csv = df_new.to_csv(index=False).encode("utf-8")
            st.download_button(
                label="📥 Descargar mi resultado (.csv)",
                data=csv,
                file_name=f"Resultado_{nombre.replace(' ','_')}_4toE.csv",
                mime="text/csv",
                use_container_width=True
            )
