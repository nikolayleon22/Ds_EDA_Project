from pathlib import Path

folders = [
    "data/raw",
    "data/processed",
    "notebooks",
    "src/data",
    "src/features",
    "src/models",
    "src/visualization",
    "src/utils",
    "reports",
    "tests"
]

files = [
    "README.md",
    "requirements.txt",
    ".gitignore",
    "main.py"
]

for folder in folders:
    Path(folder).mkdir(parents=True, exist_ok=True)

for file in files:
    Path(file).touch(exist_ok=True)

print("✅ Estructura del proyecto creada correctamente.")