import os
from html import escape


def format_time(value):
    if not value:
        return "Unknown"

    date, time = value.split("T")
    hour, minute = map(int, time[:5].split(":"))

    period = "AM" if hour < 12 else "PM"
    hour = hour % 12 or 12

    return f"{date} {hour}:{minute:02d} {period}"


def format_duration(minutes):
    hours, minutes = divmod(minutes, 60)
    return f"{hours}h {minutes}m"


def build_flight_details(best_flight):
    flight = best_flight["flight"]

    html = f"""
    <div class="flight-info">
        <p><strong>From:</strong>
        {escape(best_flight['home_airport'])}</p>

        <p><strong>To:</strong>
        {escape(best_flight['destination_airport'])}</p>

        <p><strong>Round-trip price per traveler:</strong>
        ${flight['price']['amount']:,.2f}</p>
    """

    for direction, title in [
        ("outbound", "Outbound Flight"),
        ("inbound", "Return Flight")
    ]:
        itinerary = flight[direction]
        segments = itinerary["segments"]
        stops = len(segments) - 1

        html += f"""
        <h3>{title}</h3>

        <p><strong>Airline:</strong>
        {escape(itinerary['carrier'])}</p>

        <p><strong>Duration:</strong>
        {format_duration(itinerary['duration_minutes'])}</p>

        <p><strong>Stops:</strong> {stops}</p>

        <ul>
        """

        for segment in segments:
            flight_number = (
                segment["marketing_carrier_code"]
                + segment["flight_number"]
            )

            html += f"""
            <li>
                <strong>Flight {escape(flight_number)}</strong><br>

                {escape(segment['departure_airport'])}
                →
                {escape(segment['arrival_airport'])}<br>

                Departure:
                {format_time(segment['departure_time_local'])}<br>

                Arrival:
                {format_time(segment['arrival_time_local'])}
            </li>
            """

        html += "</ul>"

    html += "</div>"

    return html


def build_report(results):
    html = """
<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">
<title>Cruise Comparison</title>

<style>
body {
    font-family: Arial, sans-serif;
    margin: 30px;
}

h1 {
    color: #003366;
}

table {
    width: 100%;
    border-collapse: collapse;
}

th {
    background: #003366;
    color: white;
    padding: 10px;
}

td {
    padding: 10px;
    border-bottom: 1px solid #ddd;
}

tr:nth-child(even) {
    background-color: #f5f5f5;
}

.best {
    background-color: #c8f7c5 !important;
    font-weight: bold;
}

details {
    cursor: pointer;
}

summary {
    color: #0000ee;
    text-decoration: underline;
}

.flight-info {
    background-color: #eef5ff;
    padding: 15px;
    margin-top: 10px;
    border-radius: 5px;
    min-width: 250px;
    text-align: left;
    font-weight: normal;
}

.flight-info li {
    margin-bottom: 15px;
    line-height: 1.6;
}

.flight-info h3 {
    color: #003366;
}
</style>
</head>

<body>

<h1>Cruise Comparison</h1>

<table>
<tr>
    <th>Rank</th>
    <th>Ship</th>
    <th>Cruise</th>
    <th>Departure Port</th>
    <th>Cruise Departure</th>
    <th>Cruise Return</th>
    <th>Nights</th>
    <th>Cruise Price</th>
    <th>Flight Price</th>
    <th>Total Cost</th>
    <th>Cost/Night</th>
    <th>Cruise</th>
    <th>Flights</th>
    <th>Remove</th>
</tr>
"""

    for index, result in enumerate(results):
        row_class = "best" if index == 0 else ""
        rank = index + 1

        flight_details = build_flight_details(
            result["flight_details"]
        )

        html += f"""
<tr class="{row_class}">
    <td>{rank}</td>
    <td>{escape(str(result['ship']))}</td>
    <td>{escape(str(result['cruise']))}</td>
    <td>{escape(str(result.get('port', 'Unknown')))}</td>
    <td>{result['departure']}</td>
    <td>{result['return']}</td>
    <td>{result['nights']}</td>
   <td>${result['cruise_price']:,.2f}</td>
    <td>${result['flight_price']:,.2f}</td>
    <td>${result['total_cost']:,.2f}</td>
    <td>${result['cost_per_night']:,.2f}</td>

    <td>
        <a href="{escape(str(result['cruise_url']), quote=True)}"
           target="_blank"
           rel="noopener noreferrer">
            View Cruise
        </a>
    </td>

    <td>
        <details>
            <summary>Flight Details</summary>
            {flight_details}
        </details>
    </td>

    <td>
        <form action="/remove-cruise" method="POST"
              onsubmit="return confirm('Remove this cruise?');">

            <input
                type="hidden"
                name="cruise_url"
                value="{escape(str(result['cruise_url']), quote=True)}"
            >

            <button type="submit"
                style="background: #cc3333;
                       color: white;
                       border: none;
                       padding: 8px 12px;
                       cursor: pointer;
                       border-radius: 4px;">
                Remove
            </button>

        </form>
    </td>
</tr>
"""

    html += """
</table>

</body>
</html>
"""

    with open(
        "cruise_report.html",
        "w",
        encoding="utf-8"
    ) as f:
        f.write(html)

    print("Opening report...")
    print(os.path.abspath("cruise_report.html"))

