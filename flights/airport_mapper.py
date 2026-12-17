"""
Airport Mapper

Maps cruise departure ports to nearby airports.
"""

PORT_TO_AIRPORTS = {

    # Florida
    "Fort Lauderdale, Florida": ["FLL", "MIA"],
    "Miami, Florida": ["MIA", "FLL"],

    "Orlando (Port Canaveral), Florida": [
        "MCO", "MLB", "SFB"
    ],

    "Tampa, Florida": ["TPA"],

    # Texas
    "Galveston, Texas": ["HOU", "IAH"],

    # Louisiana
    "New Orleans, Louisiana": ["MSY"],

    # California
    "Los Angeles, California": ["LAX", "LGB"],
    "San Diego, California": ["SAN"],

    # New York area
    "Cape Liberty (New York), New Jersey": ["EWR", "LGA", "JFK"],

    # Massachusetts
    "Boston, Massachusetts": ["BOS"],

    # Maryland
    "Baltimore, Maryland": ["BWI"],
}
