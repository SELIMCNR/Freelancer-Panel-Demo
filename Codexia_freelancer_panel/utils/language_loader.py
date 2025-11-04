import json

def load_language(lang="tr"):
    with open(f"assets/translations/{lang}.json", "r", encoding="utf-8") as f:
        return json.load(f)