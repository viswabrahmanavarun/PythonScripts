import shutil
import os
from datetime import datetime

source_dir = "ImportantData"
backup_dir = "Backup"

if not os.path.exists(backup_dir):
    os.makedirs(backup_dir)

timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
backup_name = f"backup_{timestamp}"
backup_path = os.path.join(backup_dir, backup_name)

try:
    shutil.copytree(source_dir, backup_path)
    print(f"Backup Successful! Files copied to: {backup_path}")
except Exception as e:
    print(f"Backup Failed! Error: {e}")
