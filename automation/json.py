import json
from config import SERVICES_JSON_FILE

def load_services(path=SERVICES_JSON_FILE):
    with open(path, "r", encoding="utf-8") as f:
        data = json.load(f)

    return data["services"]
