from pathlib import Path
import shutil

history_source = Path("previous-report") / "history"
history_distination = Path("allure-results") / "history"

if history_source.is_dir():
    shutil.copytree(
        history_source,
        history_distination,
        dirs_exist_ok=True
    )
    print("История скопирована")
else:
    print("Предыдущая история не найдена")