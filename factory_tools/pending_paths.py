"""Resolucion canonica de WORKING FOLDER/_pending (fuera de dist/ y WebUI/)."""
import os
from pathlib import Path

def resolve_pending_dir(repo_root: Path | None = None) -> Path:
    env = os.environ.get("ABDSYNTHS_BANKS_DIR", "").strip()
    if env:
        return Path(env) / "_pending"
    base = repo_root if repo_root is not None else Path(__file__).resolve().parents[2]
    return base / "WORKING FOLDER" / "_pending"
