from pathlib import Path

# Carpeta de exports
exports_dir = Path("knowledge/exports")

# Verificar existencia
if exports_dir.exists():

    # Buscar archivos .docx
    files = exports_dir.glob("*.docx")

    deleted_count = 0

    for file in files:
        file.unlink()
        print(f"Eliminado: {file.name}")
        deleted_count += 1

    print(f"\nTotal eliminados: {deleted_count}")

else:
    print("La carpeta knowledge/exports no existe.")