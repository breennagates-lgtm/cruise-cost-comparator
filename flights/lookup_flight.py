from flights.ignav_client import search_flights
from flights.airport_mapper import (PORT_TO_AIRPORTS)
from flights.flight_filters import (under_max_duration, after_noon,same_day_return,arrives_day_before)
from datetime import timedelta

HOME_AIRPORTS = [
    "MKE",
    "ATW",
    "ORD",
    "MDW"
]


def lookup_flight(cruise):
    destination_airports = PORT_TO_AIRPORTS[
        cruise["port"]
    ]

    departure_date = str(
        cruise["departure_date"] - timedelta(days=1)
    )

    return_date = str(cruise["return_date"])

    valid_flights = []

    for home_airport in HOME_AIRPORTS:
        for destination_airport in destination_airports:

            flight = search_flights(
                origin=home_airport,
                destination=destination_airport,
                departure_date=departure_date,
                return_date=return_date
            )

            if flight is None:
                continue

            if len(flight["itineraries"]) == 0:
                continue

            for itinerary in flight["itineraries"]:
                if not arrives_day_before(itinerary, cruise):
                    continue

                if not under_max_duration(itinerary):
                    continue

                if not after_noon(itinerary):
                    continue

                if not same_day_return(itinerary):
                    continue

                price = itinerary["price"]["amount"]

                valid_flights.append({
                    "flight": itinerary,
                    "home_airport": home_airport,
                    "destination_airport": destination_airport,
                    "price": price
                })

    if len(valid_flights) == 0:
        return None

    return min(
        valid_flights,
        key=lambda x: x["price"]
    )