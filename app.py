from pathlib import Path
from flask import Flask, flash
import json
from urllib.parse import urlparse
from flask import request, redirect, url_for
import subprocess
import sys
from scraper.royal_caribbean import scrape_cruise
from flights.lookup_flight import lookup_flight
from cruises.create_result import create_result
from reports.build_report import build_report


app = Flask(__name__)
app.secret_key = "cruise-comparator-local"

@app.route("/")
def home():

    report_path = (
        Path(__file__).resolve().parent
        / "cruise_report.html"
    )

    if not report_path.exists():
        return "No cruise comparison report found yet."

    with open(report_path, "r", encoding="utf-8") as file:
        html = file.read()
    from flask import get_flashed_messages

    messages = get_flashed_messages()

    message_html = ""

    for message in messages:
        message_html += f"""
        <div style="
            background-color: #fff3cd;
            color: #856404;
            padding: 12px;
            margin-bottom: 15px;
            border-radius: 5px;
            border: 1px solid #ffeeba;
        ">
            {message}
        </div>
        """
    add_cruise_form = """
    <div style="margin-bottom: 25px;">

        <h2>Add a Cruise</h2>

        <form action="/add-cruise" method="POST">

            <input
                type="url"
                name="cruise_url"
                placeholder="Paste Royal Caribbean URL"
                style="width: 500px; max-width: 100%; padding: 10px;"
                required
            >

            <button type="submit"
                style="padding: 10px; background: #003366;
                color: white; border: none; cursor: pointer;">
                Add Cruise
            </button>

         </form>

        <form action="/refresh" method="POST"
              style="margin-top: 15px;">

            <button type="submit"
                style="padding: 10px;
                background: #003366;
                color: white;
                border: none;
                cursor: pointer;">

                Refresh Prices

            </button>

        </form>

<div id="loading-message" style="display: none; margin-top: 20px;">

    <div class="spinner"></div>

    <p id="loading-text">
        Processing cruise and searching for flights...
    </p>

    <p>
        Please keep this page open.
    </p>

</div>
<style>
.spinner {
    border: 5px solid #eeeeee;
    border-top: 5px solid #003366;
    border-radius: 50%;
    width: 35px;
    height: 35px;
    animation: spin 1s linear infinite;
}

@keyframes spin {
    100% {
        transform: rotate(360deg);
    }
}
</style>
<script>
document.addEventListener("DOMContentLoaded", function() {

    const addForm = document.querySelector(
        'form[action="/add-cruise"]'
    );

    const refreshForm = document.querySelector(
        'form[action="/refresh"]'
    );

    const loadingMessage = document.getElementById(
        "loading-message"
    );

    const loadingText = document.getElementById(
        "loading-text"
    );

    function showLoading(form, message) {
        loadingText.textContent = message;
        loadingMessage.style.display = "block";

        const button = form.querySelector(
            'button[type="submit"]'
        );

        if (button) {
            button.disabled = true;
            button.textContent = "Processing...";
        }
    }

    addForm.addEventListener("submit", function() {
        showLoading(
            addForm,
            "Adding cruise and searching for flights..."
        );
    });

    refreshForm.addEventListener("submit", function() {
        showLoading(
            refreshForm,
            "Refreshing all cruise and flight prices..."
        );
    });

});
</script>
    </div>
    """

    html = html.replace(
        "<body>",
        "<body>" + message_html + add_cruise_form,
        1
    )

    return html


@app.route("/add-cruise", methods=["POST"])
def add_cruise():

    new_url = request.form.get("cruise_url", "").strip()
    parsed = urlparse(new_url)

    # Validate the Royal Caribbean URL
    if (
        parsed.scheme not in ("http", "https")
        or parsed.hostname not in (
            "www.royalcaribbean.com",
            "royalcaribbean.com"
        )
        or parsed.path != "/checkout/summary"
    ):
        return "Please enter a valid Royal Caribbean cruise URL.", 400

    project_folder = Path(__file__).resolve().parent

    urls_file = project_folder / "data" / "cruise_urls.json"
    results_file = project_folder / "data" / "comparison_results.json"

    # Load saved cruise URLs
    with open(urls_file, "r", encoding="utf-8") as file:
        urls = json.load(file)

    # Prevent duplicate cruises
    if new_url in urls:
        flash("This cruise is already in your comparison list.")
        return redirect(url_for("home"))

    # Load existing comparison results
    with open(results_file, "r", encoding="utf-8") as file:
        results = json.load(file)

    print("Processing new cruise...", flush=True)

    # Scrape ONLY the new cruise
    try:
        cruise = scrape_cruise(new_url)

        # Check whether this sailing already exists
        for existing in results:
            if (
                    existing["ship"] == cruise["ship"]
                    and existing["departure"] == str(cruise["departure_date"])
                    and existing["return"] == str(cruise["return_date"])
            ):
                flash("This cruise sailing is already in your comparison list.")
                return redirect(url_for("home"))

        # Search flights ONLY for the new cruise
        best_flight = lookup_flight(cruise)

    except Exception as error:
        app.logger.exception("Failed to process new cruise")
        return "Could not process this cruise. Check the PyCharm terminal.", 500

    if best_flight is None:
        return "No valid flights found for this cruise.", 422

    # Calculate the complete vacation cost
    result = create_result(cruise, best_flight)

    # Add the new comparison to existing results
    results.append(result)

    # Sort by total vacation cost
    results.sort(key=lambda x: x["total_cost"])

    # Save comparison results
    with open(results_file, "w", encoding="utf-8") as file:
        json.dump(
            results,
            file,
            indent=4,
            default=str
        )

    # Save the new cruise URL
    urls.append(new_url)

    with open(urls_file, "w", encoding="utf-8") as file:
        json.dump(urls, file, indent=4)

    # Rebuild the comparison using saved results
    build_report(results)

    print("New cruise added successfully!", flush=True)

    return redirect(url_for("home"))
@app.route("/remove-cruise", methods=["POST"])
def remove_cruise():

    # Get the URL of the cruise being removed
    cruise_url = request.form.get("cruise_url", "").strip()

    if not cruise_url:
        return "No cruise selected.", 400

    project_folder = Path(__file__).resolve().parent

    urls_file = (
        project_folder / "data" / "cruise_urls.json"
    )

    results_file = (
        project_folder / "data" / "comparison_results.json"
    )

    # Load saved cruise URLs
    with open(urls_file, "r", encoding="utf-8") as file:
        urls = json.load(file)

    # Load saved comparisons
    with open(results_file, "r", encoding="utf-8") as file:
        results = json.load(file)

    # Make sure the cruise exists
    if (
        cruise_url not in urls
        and not any(
            result["cruise_url"] == cruise_url
            for result in results
        )
    ):
        return "Cruise not found.", 404

    # Remove the cruise URL
    urls = [
        url for url in urls
        if url != cruise_url
    ]

    # Remove the saved comparison
    results = [
        result for result in results
        if result["cruise_url"] != cruise_url
    ]

    # Sort the remaining cruises
    results.sort(key=lambda x: x["total_cost"])

    # Save updated URLs
    with open(urls_file, "w", encoding="utf-8") as file:
        json.dump(urls, file, indent=4)

    # Save updated comparisons
    with open(results_file, "w", encoding="utf-8") as file:
        json.dump(results, file, indent=4)

    # Rebuild the report using saved information
    build_report(results)

    print("Cruise removed successfully!", flush=True)

    return redirect(url_for("home"))

@app.route("/refresh", methods=["POST"])
def refresh_prices():

    print("Refreshing cruise comparisons...", flush=True)

    project_folder = Path(__file__).resolve().parent

    result = subprocess.run(
        [
            sys.executable,
            str(project_folder / "refresh_all_flights.py")
        ],
        cwd=project_folder,
        capture_output=True,
        text=True
    )

    if result.stdout:
        print(result.stdout, flush=True)

    if result.stderr:
        print(result.stderr, flush=True)

    if result.returncode != 0:
        return (
            "Refresh failed. Check your PyCharm terminal "
            "for the error.",
            500
        )

    return redirect(url_for("home"))


if __name__ == "__main__":
    app.run(debug=True)