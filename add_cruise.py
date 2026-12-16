import json
from pathlib import Path

URLS_FILE = Path(__file__).resolve().parent / "data" / "cruise_urls.json"


def add_cruise(new_url):
    new_url = new_url.strip()

    if not new_url:
        return "Please enter a cruise URL."

    with open(URLS_FILE, "r") as f:
        urls = json.load(f)

    if new_url in urls:
        return "This cruise already exists."

    urls.append(new_url)

    with open(URLS_FILE, "w") as f:
        json.dump(urls, f, indent=4)

    return "Cruise added successfully!"