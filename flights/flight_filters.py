from datetime import datetime
from datetime import timedelta


def arrives_day_before(itinerary, cruise):
    segments = itinerary["outbound"]["segments"]

    arrival = segments[-1]["arrival_time_local"]
    arrival_date = arrival.split("T")[0]

    cruise_date = cruise["departure_date"]
    required_date = cruise_date - timedelta(days=1)

    return arrival_date == str(required_date)

def after_noon(itinerary):
    departure_time = itinerary["inbound"]["segments"][0]["departure_time_local"]

    departure = datetime.fromisoformat(departure_time)

    return departure.hour >= 12

def under_max_duration(itinerary):
    max_minutes = 8 * 60

    outbound = itinerary["outbound"]["duration_minutes"]
    inbound = itinerary["inbound"]["duration_minutes"]

    return outbound <= max_minutes and inbound <= max_minutes

def same_day_return(itinerary):
    segments = itinerary["inbound"]["segments"]

    departure = segments[0]["departure_time_local"]
    arrival = segments[-1]["arrival_time_local"]

    departure_date = departure.split("T")[0]
    arrival_date = arrival.split("T")[0]

    return departure_date == arrival_date