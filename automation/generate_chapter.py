from docx import Document
from datetime import datetime
from pathlib import Path

# =========================
# CONFIGURACIÓN
# =========================

chapter_title = "Capitulo_04_Preprocessing"

chapter_content = """
Preprocessing es una etapa crítica en Data Science.

Incluye:
- missing values
- scaling
- encoding
- binning
- normalización

El objetivo NO es solamente limpiar datos.

El objetivo es transformar datos crudos en información utilizable para inferencia y modelado.
"""

# =========================
# RUTAS
# =========================

export_path = Path("knowledge/exports")
export_path.mkdir(parents=True, exist_ok=True)

# =========================
# CREAR DOCUMENTO
# =========================


doc = Document()

# Título

doc.add_heading(chapter_title, level=1)

# Fecha

doc.add_paragraph(f"Generado: {datetime.now()}")

# Contenido

doc.add_paragraph(chapter_content)

# Nombre archivo

filename = export_path / f"{chapter_title}.docx"

# Guardar

doc.save(filename)

print(f"Documento generado correctamente: {filename}")