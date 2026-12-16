import json

from scraper.royal_caribbean import scrape_cruise


def load_cruises():
    with open(
            "data/cruise_urls.json",
            "r"
    ) as f:
        urls = json.load(f)

    cruises = []

    for url in urls:
        cruises.append(
            scrape_cruise(url)
        )

    return cruises