"""
Module to read and plot grouped population data (2004–2014) for ASEAN countries.
"""

import csv
from grouped_bar_plot import plot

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

YEARS = list(range(2004, 2015))


def population_of_asian_countries(data_path, years):
    """Read population data for ASEAN countries across multiple years.

    Args:
        data_path (str): Path to the CSV file containing population data.
        years (list[int]): List of years to extract population data for.

    Returns:
        dict[int, dict[str, int]]: A dictionary mapping years to
                                   dictionaries of country population data.
    """
    population_data = {year: {} for year in years}
    with open(data_path, mode="r", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        for row in reader:
            country = row["country"].strip()
            year = int(row["year"])
            if country in ASEAN_COUNTRIES and year in years:
                population = int(float(row["population"]))
                population_data[year][country] = population
    return population_data


if __name__ == "__main__":
    population_data = population_of_asian_countries(data_path=DATA_CSV, years=YEARS)

    plot(
        population_data,
        ASEAN_COUNTRIES,
        YEARS,
        path="outputs/q04_grouped_plot",
    )
