# Comparador SQL vs NoSQL - Sembrando Perú

Aplicación demostrativa desarrollada con Streamlit.

## Instalación
Requiere Python 3.9 o superior.

```bash
python -m venv .venv
```

En Windows:
```bash
.venv\\Scripts\\activate
```

Instala las dependencias:
```bash
pip install -r requirements.txt
```

## Ejecutar
```bash
streamlit run app.py
```
Abre en el navegador la dirección local indicada por Streamlit (normalmente
http://localhost:8501).

## Importante
El botón de inserción solo muestra una simulación: no guarda información en
PostgreSQL ni MongoDB. Los tiempos del benchmark son valores simulados mediante
fórmulas, no mediciones reales. Para una conexión real se deben configurar las
bases de datos, credenciales y operaciones correspondientes.
