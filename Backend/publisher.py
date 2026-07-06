from pathlib import Path
import json

BASE_DIR = Path(__file__).resolve().parent.parent

PUBLISH_FOLDER = BASE_DIR / "Richness" / "public" / "published"

PUBLISH_FOLDER.mkdir(parents=True, exist_ok=True)



def generate_published_json(page_name: str, json_content: dict):

    
    latest_file = PUBLISH_FOLDER / f"{page_name}.json"

    with open(latest_file, "w", encoding="utf-8") as file:
        json.dump(json_content, file, indent=4)