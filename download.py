import shutil
from pathlib import Path

import kagglehub

path = Path(kagglehub.dataset_download(
    "nelgiriyewithana/global-weather-repository/versions/1105",
    force_download=True,
))

files = [f for f in path.rglob("*") if f.is_file()]
print("Знайдено файлів:", len(files))

data_dir = Path("data")
data_dir.mkdir(exist_ok=True)

for f in files:
    shutil.copy(f, data_dir / f.name)
    print("Скопійовано:", (data_dir / f.name).resolve())