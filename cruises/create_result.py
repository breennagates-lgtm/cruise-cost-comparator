def create_result(
        cruise,
        best_flight
):
    flight_price = (
        best_flight["flight"]["price"]["amount"]
        * cruise["traveler_count"]
    )

    flight_url = ""

    cost_per_night = (
                             cruise["trip_total"] + flight_price
                     ) / cruise["nights"]

    total_trip_cost = (
        cruise["trip_total"]
        + flight_price
    )

    return {
        "ship": cruise["ship"],
        "cruise": cruise["cruise_name"],
        "port": cruise["port"],
        "nights": cruise["nights"],
        "cruise_price": cruise["trip_total"],
        "flight_price": flight_price,
        "total_cost": total_trip_cost,
        "departure": cruise["departure_date"],
        "return": cruise["return_date"],
        "flight_url": flight_url,
        "flight_details": best_flight,
        "cruise_url": cruise["url"],
        "cost_per_night": cost_per_night
    }