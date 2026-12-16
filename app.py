import json
from pathlib import Path
from flask import Flask, render_template, request, redirect, url_for
from add_cruise import add_cruise as save_cruise
from pathlib import Path
from flask import send_file, abort


app = Flask(__name__)


@app.route("/")
def home():

    urls_file = (
        Path(__file__).resolve().parent
        / "data"
        / "cruise_urls.json"
    )

    with open(urls_file, "r") as f:
        cruises = json.load(f)

    return render_template(
        "index.html",
        cruises=cruises
    )


@app.route("/add-cruise", methods=["POST"])
def add_cruise_route():

    cruise_url = request.form.get("cruise_url", "")

    message = save_cruise(cruise_url)

    print(message)

    return redirect(url_for("home"))

@app.route("/report")
def view_report():

    report_path = (
        Path(__file__).resolve().parent
        / "cruise_report.html"
    )

    if not report_path.exists():
        abort(404, description="Generate a cruise report first.")

    return send_file(report_path)


if __name__ == "__main__":
    app.run(debug=True)