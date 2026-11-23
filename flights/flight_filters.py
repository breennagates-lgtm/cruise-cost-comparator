from datetime import datetime


def after_noon(itinerary):
    departure_time = itinerary["inbound"]["segments"][0]["departure_time_local"]

    departure = datetime.fromisoformat(departure_time)

    return departure.hour >= 12