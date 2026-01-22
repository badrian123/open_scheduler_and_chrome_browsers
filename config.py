import os
from pathlib import Path

APP_NAME = "open_scheduler_and_chrome_browsers"
APP_DIR = Path(__file__).resolve().parents[1] / APP_NAME
CHROME_PROFILES_DIR = APP_DIR / "chrome_profiles"
SERVICES_JSON_FILE = APP_DIR / "services.json"

# Attempts to locate Chrome inside Program Files (x86)
# This is the default install location on many Windows systems
CHROME_EXE_PATH = Path(os.environ.get("PROGRAMFILES(X86)", "")) / "Google/Chrome/Application/chrome.exe"

# Default Chrome launch arguments
CHROME_BASE_ARGS = [
    "--new-window",
    "--disable-session-crashed-bubble",
    "--disable-restore-session-state",
    "--no-first-run",
    "--no-default-browser-check",
]