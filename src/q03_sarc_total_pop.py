"""
Module to read and plot the total population of SAARC countries by year.
"""

import csv
from bar_plots import plot

DATA_CSV = "/home/aravindkumar/Desktop/UN_Population/data/country_pop.csv"

SAARC_COUNTRIES = [
    "Afghanistan",
    "Bangladesh",
    "Bhutan",
    "India",
    "Maldives",
    "Nepal",
    "Pakistan",
    "Sri Lanka",
]


def saarc_country_population(data_path):
    """Read and calculate the total SAARC population for each year.

    Args:
        data_path (str): Path to the CSV file containing population data.

    Returns:
        dict[int, float]: Dictionary mapping years to total SAARC population.
    """
    population_by_year = {}
    with open(data_path, mode="r", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        for row in reader:
            country = row["country"].strip()
            year = int(row["year"])
            population = float(row["population"])
            if country in SAARC_COUNTRIES:
                population_by_year[year] = population_by_year.get(year, 0) + population
    return population_by_year


if __name__ == "__main__":
    saarc_total_population = saarc_country_population(data_path=DATA_CSV)
    years = list(saarc_total_population.keys())
    total_population = list(saarc_total_population.values())

    plot(
        x_bar=years,
        y_bar=total_population,
        x_label="Years",
        y_label="SAARC Total Population",
        title="SAARC Total Population from 1960–2023",
        xticks=years[::1],
        path="outputs/q03_saarc_country_population",
    )
