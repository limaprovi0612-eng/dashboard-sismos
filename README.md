# 🌍 Dashboard Interactivo: Terremotos Significativos (1965–2016)

## Descripción del Proyecto
Este proyecto transforma el Análisis Exploratorio de Datos (EDA) desarrollado sobre el catálogo histórico *Significant Earthquakes, 1965–2016* del Servicio Geológico de los Estados Unidos (USGS) en una aplicación web interactiva construida con Python y Streamlit. El objetivo es comunicar los patrones espaciales, físicos y temporales de 23.412 eventos sísmicos de magnitud $\ge 5.5$ a audiencias no técnicas y tomadores de decisiones.

A diferencia de un informe estadístico tradicional, este tablero permite filtrar dinámicamente por tipo de evento, rango de magnitud y régimen de profundidad, integrando visualizaciones claras, validación estadística y recomendaciones prácticas para la gestión del riesgo territorial.

## 🔗 Enlaces del Proyecto
* **Dashboard publicado en Streamlit Community Cloud:** https://limaprovi0612-eng-dashboard-sismos-app-qinz4l.streamlit.app

* **Captura de pantalla:** ![Vista del Dashboard](captura_dashboard.png)

## 📌 Hallazgos Principales del EDA
* **Predominio superficial:** El 79.9 % de los sismos significativos ocurren a profundidades menores o iguales a 70 km.
* **Independencia entre profundidad y magnitud:** No existe relación lineal ($r = 0.02$) entre la profundidad del hipocentro y la magnitud liberada.
* **Concentración geográfica:** Los sismos profundos ($> 300$ km) se alinean estrictamente en zonas de subducción como el Cinturón de Fuego del Pacífico y los Andes centrales.
* **Diferencia entre eventos naturales y artificiales:** Los terremotos naturales presentan una magnitud media significativamente superior a las explosiones nucleares catalogadas.

## 💻 Instalación y Ejecución Local
1. Clonar este repositorio:
   `git clone https://github.com/limaprovi0612-eng/dashboard-sismos.git`

2. Instalar las dependencias:
   `pip install -r requirements.txt`
3. Ejecutar la aplicación:
   `streamlit run app.py`

---
**Autora:** Lina María Proaños Villanueva  
**Curso:** Programación para el análisis de datos (203008069) — Grupo 37  
**Institución:** Universidad Nacional Abierta y a Distancia (UNAD)  
**Fecha:** Diciembre de 2026
