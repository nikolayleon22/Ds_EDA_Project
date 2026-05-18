import os
from datetime import datetime

message = f"Auto update - {datetime.now()}"

os.system("git add .")
os.system(f'git commit -m "{message}"')
os.system("git push")

print("Cambios subidos correctamente")