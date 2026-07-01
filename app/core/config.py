from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parent.parent.parent

APP_DIR = PROJECT_ROOT / "app"
DOCS_DIR = PROJECT_ROOT / "docs"
LOG_DIR = PROJECT_ROOT / "logs"

API_PREFIX = "/api/v1"

DEFAULT_TIMEOUT = 60
