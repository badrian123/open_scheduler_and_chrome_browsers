from config import CHROME_PROFILES_DIR
from pathlib import Path

def create_default_dir(*paths: Path) -> None:
    "Create default directories if they do not exist."
    for path in paths:
        path.mkdir(parents=True, exist_ok=True)


def initiate():
    """
    Creates default directories.
    """
    create_default_dir(CHROME_PROFILES_DIR)