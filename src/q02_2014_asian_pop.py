"""
Module to read and plot the 2014 population of ASEAN countries from a CSV file.
"""

import csv
from bar_plots import plot

DATA_CSV = "/home/aravindkumar/Desktop/UN_Population/data/country_pop.csv"

ASEAN_COUNTRIES = [
    "Brunei Darussalam",
    "Cambodia",
    "Indonesia",
    "Lao PDR",
    "Malaysia",
    "Myanmar",
    "Philippines",
    "Singapore",
    "Thailand",
    "Vietnam",
]


def asian_pop_2014(data_path):
    """Read the population of ASEAN countries for the year 2014.

    Args:
        data_path (str): Path to the CSV file containing population data.

    Returns:
        dict[str, float]: Dictionary mapping ASEAN country names to their 2014 population.
    """
    asian_pop = {}
    year = 2014
    with open(data_path, mode="r", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        for row in reader:
            get_country = row["country"].strip()
            get_year = int(row["year"])
            if get_country in ASEAN_COUNTRIES and get_year == year:
                population = float(row["population"])
                asian_pop[get_country] = population
    return asian_pop


if __name__ == "__main__":
    asian_population = asian_pop_2014(data_path=DATA_CSV)

    countries = list(asian_population.keys())
    populations_2014 = list(asian_population.values())

    plot(
        x_bar=countries,
        y_bar=populations_2014,
        x_label="ASEAN Countries",
        y_label="Population",
        title="ASEAN Countries Population in 2014",
        path="outputs/q02_2014_ASIAN_pop",
    )
