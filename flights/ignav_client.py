"""
Flight API Functions

Current Status:
✓ Ignav API search working
✓ Return-after-noon filter working
✓ Cheapest valid flight selection working

Next Steps:
1. Create airport mapper
   Example:
   Miami -> MIA, FLL
   Port Canaveral -> MCO
   Galveston -> HOU, IAH

2. Connect cruise scraper output to get_best_flight()

3. Replace Google Flights scraper

4. Store selected flight details:
   - price
   - airline
   - departure time
   - return time
   - stops

5. Include selected flight in cruise report
"""

import os
import requests
from dotenv import load_dotenv
from flights.flight_filters import after_noon

load_dotenv()

API_KEY = os.getenv("IGNAV_API_KEY")


def search_flights(
        origin,
        destination,
        departure_date,
        return_date):
    """
    Sends a flight search request to Ignav
    and returns the JSON response.
    """

    headers = {
        "X-Api-Key": API_KEY
    }

    payload = {
        "origin": origin,
        "destination": destination,
        "departure_date": departure_date,
        "return_date": return_date
    } # data sent to the API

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
    """
    Finds the cheapest flight that
    returns after noon.
    """

    data = search_flights(
        origin,
        destination,
        departure_date,
        return_date
    ) # JSON response converted to Python objects

    # Store flights that pass our cruise rules
    valid_flights = []

    for itinerary in data["itineraries"]:
        if after_noon(itinerary):
            valid_flights.append(itinerary)

    if len(valid_flights) == 0:
        return None

    valid_flights.sort(
        key=lambda flight:
        flight["price"]["amount"]
    ) # Sort flights from cheapest to most expensive

    # First flight after sorting is the cheapest valid flight
    return valid_flights[0]


if __name__ == "__main__":

    best_flight = get_best_flight(
        "MKE",
        "MIA",
        "2027-03-13",
        "2027-03-21"
    )

    if best_flight is None:
        print("No valid flights found")
    else:
        print(
            "Price:",
            best_flight["price"]["amount"]
        )

        print(
            "Airline:",
            best_flight["outbound"]["carrier"]
        )

        print(
            "Return Time:",
            best_flight["inbound"]["segments"][0]["departure_time_local"]
        )