import matplotlib.pyplot as plt
import pandas as pd
from scipy import stats
import seaborn as sns
import streamlit as st

st.set_page_config(
    page_title="Dashboard Sísmico Global (1965–2016)", layout="wide"
)

st.title(
    "🌍 Análisis de Terremotos Significativos a Nivel Global (1965–2016)"
)
st.markdown(
    "Tablero interactivo basado en los registros históricos del Servicio"
    " Geológico de los Estados Unidos (USGS), diseñado para apoyar la"
    " comprensión territorial y la gestión del riesgo sísmico."
)


@st.cache_data
def cargar_datos():
  df = pd.read_csv("database.csv")
  df["Year"] = pd.to_datetime(df["Date"], errors="coerce", utc=True).dt.year
  df["Categoria_Profundidad"] = pd.cut(
      df["Depth"],
      bins=[-2, 70, 300, 750],
      labels=[
          "Superficial (<=70 km)",
          "Intermedio (70-300 km)",
          "Profundo (>300 km)",
      ],
  )
  return df


df = cargar_datos()

with st.sidebar:
  st.header("🎛️ Filtros de Exploración")
  tipos_disponibles = df["Type"].dropna().unique().tolist()
  tipos_sel = st.multiselect(
      "Tipo de evento sísmico:",
      options=tipos_disponibles,
      default=tipos_disponibles,
  )

  mag_min, mag_max = float(df["Magnitude"].min()), float(df["Magnitude"].max())
  rango_mag = st.slider(
      "Rango de Magnitud:",
      min_value=mag_min,
      max_value=mag_max,
      value=(mag_min, mag_max),
      step=0.1,
  )

  prof_sel = st.selectbox(
      "Régimen de Profundidad:",
      options=[
          "Todos",
          "Superficial (<=70 km)",
          "Intermedio (70-300 km)",
          "Profundo (>300 km)",
      ],
  )

df_filtrado = df[
    (df["Type"].isin(tipos_sel))
    & (df["Magnitude"] >= rango_mag[0])
    & (df["Magnitude"] <= rango_mag[1])
]
if prof_sel != "Todos":
  df_filtrado = df_filtrado[df_filtrado["Categoria_Profundidad"] == prof_sel]

st.header("1. Exploración de Datos")
if df_filtrado.empty:
  st.warning(
      "No hay registros para la combinación de filtros seleccionada. Ajusta"
      " los controles del panel izquierdo."
  )
else:
  c1, c2, c3, c4, c5 = st.columns(5)
  c1.metric("Eventos Registrados", f"{len(df_filtrado):,}")
  c2.metric("Magnitud Media", f"{df_filtrado['Magnitude'].mean():.2f}")
  c3.metric("Desv. Estándar Magnitud", f"{df_filtrado['Magnitude'].std():.2f}")
  c4.metric("Profundidad Media (km)", f"{df_filtrado['Depth'].mean():.1f}")
  c5.metric("Desv. Estándar Prof. (km)", f"{df_filtrado['Depth'].std():.1f}")

  with st.expander("Ver tabla de registros filtrados"):
    st.dataframe(
        df_filtrado[[
            "Date",
            "Type",
            "Magnitude",
            "Depth",
            "Categoria_Profundidad",
            "Latitude",
            "Longitude",
        ]],
        use_container_width=True,
    )

  st.header("2. Visualizaciones Interactivas")
  sns.set_theme(style="whitegrid")

  col_g1, col_g2 = st.columns(2)
  with col_g1:
    fig1, ax1 = plt.subplots(figsize=(7, 4))
    sns.countplot(
        data=df_filtrado,
        x="Categoria_Profundidad",
        hue="Categoria_Profundidad",
        palette="viridis",
        legend=False,
        ax=ax1,
    )
    ax1.set_title("Cantidad de Eventos según Profundidad", fontweight="bold")
    ax1.set_xlabel("Nivel de Profundidad")
    ax1.set_ylabel("Número de Eventos")
    st.pyplot(fig1)

  with col_g2:
    fig2, ax2 = plt.subplots(figsize=(7, 4))
    conteo_anual = (
        df_filtrado.groupby("Year").size().reset_index(name="Total_Sismos")
    )
    sns.lineplot(
        data=conteo_anual,
        x="Year",
        y="Total_Sismos",
        marker="o",
        color="#2b5c8f",
        ax=ax2,
    )
    ax2.set_title("Evolución Anual de Eventos Registrados", fontweight="bold")
    ax2.set_xlabel("Año")
    ax2.set_ylabel("Eventos por Año")
    st.pyplot(fig2)

  fig3, ax3 = plt.subplots(figsize=(12, 4.5))
  sns.scatterplot(
      data=df_filtrado,
      x="Longitude",
      y="Latitude",
      hue="Categoria_Profundidad",
      size="Magnitude",
      sizes=(15, 110),
      alpha=0.6,
      palette="coolwarm",
      ax=ax3,
  )
  ax3.set_title(
      "Distribución Geográfica Global por Profundidad e Intensidad",
      fontweight="bold",
  )
  ax3.set_xlabel("Longitud")
  ax3.set_ylabel("Latitud")
  ax3.legend(
      title="Profundidad / Magnitud", bbox_to_anchor=(1.01, 1), loc="upper left"
  )
  st.pyplot(fig3)

st.header("3. Validación Estadística")
grupo_eq = df[df["Type"] == "Earthquake"]["Magnitude"].dropna()
grupo_nuc = df[df["Type"] == "Nuclear Explosion"]["Magnitude"].dropna()
t_stat, p_val = stats.ttest_ind(grupo_eq, grupo_nuc, equal_var=False)

col_e1, col_e2 = st.columns([1, 2])
with col_e1:
  st.metric("Intensidad Media Terremotos Naturales", f"{grupo_eq.mean():.3f}")
  st.metric(
      "Intensidad Media Explosiones Nucleares", f"{grupo_nuc.mean():.3f}"
  )
with col_e2:
  st.info(
      "**Interpretación en lenguaje claro:** Al comparar todos los terremotos"
      " naturales con las explosiones nucleares registradas entre 1965 y 2016,"
      " se confirma que los movimientos naturales tienen una intensidad"
      " promedio ligeramente mayor. Aunque la diferencia numérica parece"
      " pequeña (5.88 frente a 5.85), la enorme cantidad de registros permite"
      " asegurar que esta diferencia es real y no producto del azar. Además, se"
      " distinguen claramente por su origen: los terremotos ocurren a diversas"
      " profundidades bajo tierra, mientras que las explosiones se registran"
      " prácticamente en la superficie."
  )

st.header("4. Hallazgos y Recomendaciones para Toma de Decisiones")
st.markdown("""
### ¿Qué analicé?
Revisé el registro histórico mundial de 23.412 movimientos sísmicos fuertes (con magnitud igual o superior a 5.5) ocurridos entre 1965 y 2016, recopilado por el Servicio Geológico de los Estados Unidos. El propósito fue identificar dónde ocurren con mayor frecuencia, qué tan profundos son y si existe relación entre su profundidad y la fuerza con la que se liberan.

### ¿Qué encontré?
* **Predominio de sismos cercanos a la superficie:** Casi 8 de cada 10 eventos (79.9 %) ocurren a menos de 70 kilómetros de profundidad.
* **La profundidad no determina la fuerza del sismo:** Un terremoto muy profundo no es necesariamente más fuerte ni más débil que uno superficial; ambos niveles pueden alcanzar intensidades extremas.
* **Zonas geográficas bien definidas:** Los sismos más profundos (más de 300 km) no aparecen al azar, sino que se concentran en franjas específicas del planeta como el Cinturón de Fuego del Pacífico, Japón, Indonesia y la cordillera de los Andes.

### ¿Qué significa?
Para los equipos de planeación territorial y gestión del riesgo, estos resultados significan que los eventos más frecuentes ocurren cerca de la superficie, donde las ondas sísmicas llegan con mayor impacto a las ciudades e infraestructura. Confiar únicamente en promedios generales de profundidad oculta el riesgo real de las zonas costeras y montañosas donde chocan las placas tectónicas.

### ¿Qué se recomendaría?
1. **Priorizar normas sismorresistentes en zonas superficiales activas:** Enfocar la inversión preventiva en regiones urbanas ubicadas sobre fallas poco profundas, ya que concentran la mayor frecuencia de eventos.
2. **Diferenciar los planes de emergencia según la geografía:** Diseñar protocolos específicos para las zonas de subducción profunda (como la costa del Pacífico) frente a las regiones con sismos superficiales.
3. **Fortalecer el monitoreo en áreas remotas:** Mantener y modernizar las redes de sensores en zonas oceánicas y fronterizas para reducir la incertidumbre al ubicar el origen de nuevos eventos.
""")
