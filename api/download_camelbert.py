"""Download CAMeLBERT from the team's Google Drive into models/camelbert."""
import shutil, tempfile, zipfile
from pathlib import Path
import gdown

target = Path(__file__).resolve().parents[1] / "models" / "camelbert"
with tempfile.TemporaryDirectory() as tmp:
    archive = f"{tmp}/model.zip"
    gdown.download(id="1T98U6ftBim253CUOT994nYC3bJTfi-I4", output=archive)
    zipfile.ZipFile(archive).extractall(f"{tmp}/out")
    configs = sorted(Path(f"{tmp}/out").rglob("config.json"), key=lambda p: len(p.parts))
    if not configs:
        raise SystemExit("No config.json found in the zip")
    shutil.copytree(configs[0].parent, target, dirs_exist_ok=True)
print("Saved to", target)
