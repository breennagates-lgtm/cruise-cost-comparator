import json

from cruises.load_cruises import load_cruises
from cruises.create_result import create_result
from flights.lookup_flight import lookup_flight
from reports.build_report import build_report

cruises = load_cruises()

for cruise in cruises:
    print(cruise["port"])

print("\nCruise Comparison\n")

results = []

cruise = cruises[-1]

best_flight = lookup_flight(cruise)

if best_flight is None:
    raise Exception("No flight found")

result = create_result(
    cruise,
    best_flight
)

results.append(result)

print(f"Ship: {cruise['ship']}")
print(f"Cruise: {cruise['cruise_name']}")
print(f"Guests: {cruise['guests']}")
print(f"Price: ${cruise['trip_total']:.2f}")
print(f"Nights: {cruise['nights']}")
print(f"Cost/Night: ${result['cost_per_night']:.2f}")

print(
    f"Fly From: "
    f"{best_flight['home_airport']}"
)

print(
    f"Fly To: "
    f"{best_flight['destination_airport']}"
)

print(
    f"Flight Price: "
    f"${result['flight_price']}"
)

print(
    f"Total Trip Cost: "
    f"${result['total_cost']:.2f}"
)

print()

with open("data/cruises.json", "w") as file:
    json.dump(
        cruises,
        file,
        default=str,
        indent=4
    )

results.sort(
    key=lambda x: x["total_cost"]
)

build_report(results)