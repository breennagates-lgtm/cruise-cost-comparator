from cruises.load_cruises import load_cruises
from cruises.create_result import create_result
from flights.lookup_flight import lookup_flight
from reports.build_report import build_report
import json
from pathlib import Path

cruises = load_cruises()
results = []

for cruise in cruises:
    print(f"Looking up flights for {cruise['ship']}...")

    try:
        best_flight = lookup_flight(cruise)
    except KeyError as error:
        print(f"Skipping {cruise['ship']}: {error}")
        continue

    if best_flight is None:
        print(f"No flights found for {cruise['ship']}")
        continue

    result = create_result(cruise, best_flight)
    results.append(result)

# Sort cruises from cheapest to most expensive
results.sort(key=lambda x: x["total_cost"])

# Location of our saved comparison results
results_file = (
    Path(__file__).resolve().parent
    / "data"
    / "comparison_results.json"
)

# Save all cruise and flight comparisons
with open(results_file, "w", encoding="utf-8") as file:
    json.dump(
        results,
        file,
        indent=4,
        default=str
    )

print("Comparison results saved successfully!")

# Generate the HTML report
build_report(results)

print(f"\nFinished! Updated flights for {len(results)} cruises.")