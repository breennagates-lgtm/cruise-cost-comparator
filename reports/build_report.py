import os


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

</style>
</head>

<body>

<h1>Cruise Comparison</h1>

<table>

<tr>
    <th>Rank</th>
    <th>Ship</th>
    <th>Cruise</th>
    <th>Departure</th>
    <th>Return</th>
    <th>Nights</th>
    <th>Cost/Night</th>
    <th>Cruise Price</th>
    <th>Flight Price</th>
    <th>Total Cost</th>
    <th>Cruise</th>
    <th>Flights</th>
</tr>
"""

    for index, result in enumerate(results):
        row_class = "best" if index == 0 else ""

        rank = index + 1

        html += f"""
        <tr class="{row_class}">
        <td>{rank}</td>
        <td>{result['ship']}</td>
        <td>{result['cruise']}</td>
        <td>{result['departure']}</td>
        <td>{result['return']}</td>
        <td>{result['nights']}</td>
        <td>${result['cost_per_night']:,.2f}</td>
        <td>${result['cruise_price']:,.2f}</td>
        <td>${result['flight_price']:,.2f}</td>
        <td>${result['total_cost']:,.2f}</td>
        <td>
            <a href="{result['cruise_url']}" target="_blank">
                View Cruise
            </a>
        </td>
        <td>
            <a href="{result['flight_url']}" target="_blank">
                Flight Details
            </a>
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
    os.startfile("cruise_report.html")