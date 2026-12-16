import os
import requests

from dotenv import load_dotenv

from flights.flight_filters import after_noon
from flights.airport_mapper import PORT_TO_AIRPORTS
from flights.home_airports import HOME_AIRPORTS

from scraper.royal_caribbean import scrape_cruise

load_dotenv()

API_KEY = os.getenv("IGNAV_API_KEY")


def search_flights(
        origin,
        destination,
        departure_date,
        return_date):

    headers = {
        "X-Api-Key": API_KEY
    }

    payload = {
        "origin": origin,
        "destination": destination,
        "departure_date": departure_date,
        "return_date": return_date
    }

    response = requests.post(
        "https://ignav.com/api/fares/round-trip",
        headers=headers,
        json=payload
    )

    response.raise_for_status()

    return response.json()


def get_best_flight(
        origin,
        destination,
        departure_date,
        return_date):

    data = search_flights(
        origin,
        destination,
        departure_date,
        return_date
    )

    valid_flights = []

    for itinerary in data["itineraries"]:
        if after_noon(itinerary):
            valid_flights.append(itinerary)

    if len(valid_flights) == 0:
        return None

    valid_flights.sort(
        key=lambda flight:
        flight["price"]["amount"]
    )

    return valid_flights[0]


def find_best_cruise_flight(cruise):

    destination_airports = PORT_TO_AIRPORTS[
        cruise["port"]
    ]

    departure_date = str(
        cruise["departure_date"]
    )

    return_date = str(
        cruise["return_date"]
    )

    valid_flights = []

    for home_airport in HOME_AIRPORTS:
        for destination_airport in destination_airports:

            best_flight = get_best_flight(
                home_airport,
                destination_airport,
                departure_date,
                return_date
            )

            if best_flight is None:
                continue

            valid_flights.append({
                "home_airport": home_airport,
                "destination_airport": destination_airport,
                "flight": best_flight
            })

    if len(valid_flights) == 0:
        return None

    valid_flights.sort(
        key=lambda result:
        result["flight"]["price"]["amount"]
    )

    return valid_flights[0]


if __name__ == "__main__":

    cruise = scrape_cruise(
        "https://www.royalcaribbean.com/checkout/summary?groupId=EX05PCN-1677965205&sailDate=2027-03-24&shipCode=EX&packageCode=EX05W635&destinationCode=CARIB&selectedCurrencyCode=USD&country=USA&cabinClassType=INTERIOR&_gl=1*jhsy2l*_up*MQ..&gclid=cd20621358f01da041120917f63feba7&gclsrc=3p.ds&roomIndex=0&r0a=2&r0c=0&r0b=n&r0r=n&r0s=n&r0q=n&r0t=n&r0d=INTERIOR&r0D=y&rgVisited=true&r0C=y&r0e=ZI&r0L=y&r0f=ZI&r0g=BESTRATE&r0h=n&r0A=875&r0p=M"
    )

    best_flight = find_best_cruise_flight(
        cruise
    )

    if best_flight is None:
        print("No valid flights found")

    else:
        import json

        print(json.dumps(best_flight, indent=4))
        print(
            "Home Airport:",
            best_flight["home_airport"]
        )

        print(
            "Destination Airport:",
            best_flight["destination_airport"]
        )

        print(
            "Price:",
            best_flight["flight"]["price"]["amount"]
        )