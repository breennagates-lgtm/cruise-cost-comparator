from pathlib import Path
from flask import Flask
import json
from urllib.parse import urlparse
from flask import request, redirect, url_for
import subprocess
import sys

app = Flask(__name__)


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

    </div>
    """

    html = html.replace(
        "<body>",
        "<body>" + add_cruise_form,
        1
    )

    return html


@app.route("/add-cruise", methods=["POST"])
def add_cruise():

    new_url = request.form.get("cruise_url", "").strip()
    parsed = urlparse(new_url)

    if (
        parsed.scheme not in ("http", "https")
        or parsed.hostname not in (
            "www.royalcaribbean.com",
            "royalcaribbean.com"
        )
        or parsed.path != "/checkout/summary"
    ):
        return "Please enter a valid Royal Caribbean cruise URL.", 400

    urls_file = (
        Path(__file__).resolve().parent
        / "data"
        / "cruise_urls.json"
    )

    with open(urls_file, "r", encoding="utf-8") as file:
        urls = json.load(file)

    if new_url in urls:
        print("Cruise already exists.")
    else:
        urls.append(new_url)

        with open(urls_file, "w", encoding="utf-8") as file:
            json.dump(urls, file, indent=4)

        print("Cruise URL saved successfully!")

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