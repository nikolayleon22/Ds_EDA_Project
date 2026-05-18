from pathlib import Path
import shutil

# Carpeta Downloads
source_dir = Path(r"C:\Users\IKKON\Downloads")

# Carpeta destino del proyecto
target_dir = Path("knowledge/exports")

# Crear carpeta si no existe
target_dir.mkdir(parents=True, exist_ok=True)

# Buscar solo archivos específicos
docx_files = source_dir.glob("Capitulo_*.docx")

# Copiar archivos filtrados
for file in docx_files:
    destination = target_dir / file.name
    shutil.copy(file, destination)
    print(f"Copiado: {file.name}")

print("\nExportación filtrada completada.")