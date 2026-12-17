# Cruise Cost Comparator

A Python web application that compares Royal Caribbean cruise vacations
by combining cruise fares and airfare to estimate the total cost of a trip.

The application allows users to save cruises, refresh pricing information,
and compare vacation options through a Flask web interface.

## Features

### Cruise Management
- Add Royal Caribbean cruises using booking URLs
- Remove cruises from the saved list
- Refresh cruise information and pricing
- Manage cruises through a web interface
- Store cruise URLs and information in JSON files

### Cruise Information
Uses Playwright to retrieve information from Royal Caribbean, including:

- Cruise name
- Ship name
- Departure port
- Departure and return dates
- Number of nights
- Number of travelers
- Total cruise price

### Flight Searches
- Retrieves flight information using the Ignav Flight API
- Searches flights from multiple home airports:
  - Milwaukee (MKE)
  - Appleton (ATW)
  - Chicago O'Hare (ORD)
  - Chicago Midway (MDW)
- Maps cruise departure ports to nearby airports
- Filters return flights to departures at 12:00 PM or later
- Selects the cheapest qualifying flight itinerary

### Cost Comparison
- Combines cruise and airfare prices
- Calculates estimated total vacation cost
- Calculates cost per night
- Generates an HTML comparison report
- Helps identify more affordable cruise vacations

## Technologies Used

| Technology | Purpose |
|------------|---------|
| Python | Application logic and data processing |
| Flask | Web application framework |
| Playwright | Browser automation and cruise data scraping |
| Ignav API | Flight price searches |
| HTML | Web interface and reports |
| CSS | Web interface styling |
| JSON | Cruise data storage |

## Project Structure

cruise-cost-comparator/
│
├── app.py
├── main.py
├── add_cruise.py
├── remove_cruise.py
├── refresh_all_flights.py
│
├── cruises/
│   ├── create_result.py
│   └── load_cruises.py
│
├── data/
│   ├── cruise_urls.json
│   ├── cruises.json
│   └── comparison_results.json
│
├── flights/
│   ├── airport_mapper.py
│   ├── find_best_cruise_flight.py
│   ├── flight_filters.py
│   ├── home_airports.py
│   ├── ignav_client.py
│   └── lookup_flight.py
│
├── models/
│   └── cruise.py
│
├── reports/
│   └── build_report.py
│
├── scraper/
│   └── royal_caribbean.py
│
├── templates/
│   └── index.html
│
├── tests/
│   ├── test_playwright.py
│   └── test_royal_caribbean.py
│
├── .gitignore
├── README.md
└── requirements.txt

## Installation

### 1. Clone the Repository

```bash
git clone <repository-url>
cd cruise-cost-comparator
```

### 2. Create a Virtual Environment

```bash
python -m venv .venv
```

Activate the virtual environment.

Windows:

```bash
.venv\Scripts\activate
```

Mac/Linux:

```bash
source .venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Install Playwright Chromium

```bash
playwright install chromium
```

### 5. Configure the Flight API

The application uses the Ignav API to retrieve flight information.

Create a `.env` file in the project directory and configure
the required API credentials.

API credentials should never be committed to GitHub.

## Running the Application

Start the Flask application:

```bash
python app.py
```

Open the local URL displayed in the terminal.

The web interface allows you to:

1. Add a Royal Caribbean cruise URL.
2. View saved cruises.
3. Remove cruises.
4. Refresh cruise information.
5. Compare cruise and airfare costs.

## How It Works

### Step 1: Add a Cruise

The user enters a Royal Caribbean booking URL.

The application saves the URL for future comparisons.

### Step 2: Retrieve Cruise Information

Playwright opens the Royal Caribbean booking page and
extracts cruise details, including dates, departure port,
ship name, and pricing.

### Step 3: Find Nearby Airports

The airport mapper identifies airports near the cruise's
departure port.

For example:

Miami, Florida → MIA, FLL

Galveston, Texas → HOU, IAH

Cape Liberty (New York), New Jersey → EWR, LGA, JFK

### Step 4: Search Flights

The application searches for airfare using the Ignav API.

Flight searches consider multiple home airports and
destination airports.

Return flights departing before noon are excluded.

### Step 5: Calculate Vacation Costs

The application combines cruise pricing and airfare to
estimate the total vacation cost.

Cost per night is calculated using the trip total and
the number of cruise nights.

### Step 6: Display Results

The application generates an HTML comparison report to
help users evaluate cruise vacation options.

## Screenshots

## Screenshots

### Cruise Comparison Dashboard

The dashboard displays saved cruises ranked by total vacation cost,
including cruise fares, airfare, and cost per night.

![Cruise Comparison Dashboard](screenshots/cruise_comparison.png)

## Current Limitations

- Supports Royal Caribbean booking URLs
- Cruise scraping depends on Royal Caribbean's website structure
- Flight availability and pricing depend on the Ignav API
- Airport mappings are limited to configured departure ports
- Prices may change between searches
- Flight searches can take time when comparing multiple airports
- Ground transportation costs are not currently included

## Future Improvements

- Expand supported cruise departure ports
- Improve flight search performance
- Enhance the web interface
- Add cruise price history tracking
- Include ground transportation estimates
- Support additional cruise lines

## Project Background

This project began as a personal tool to compare the true
cost of cruise vacations.

Rather than comparing cruise fares alone, the goal was to
include airfare and identify which vacation options offered
the best overall value.

The project has evolved from a Python script that generated
HTML reports into a Flask web application with cruise
management, automated data collection, flight searches,
and cost comparisons.

It also serves as a practical project for developing skills
in Python programming, API integration, browser automation,
data processing, and web application development.

## Author

**BreEnna Beth Gates**

Computer Science Student  
University of Wisconsin–Milwaukee

Created as a personal programming project and portfolio
application.