"""
Module to read and plot India's population data from a CSV file.
"""

import csv
from bar_plots import plot

DATA_CSV = "/home/aravindkumar/Desktop/UN_Population/data/country_pop.csv"


def india_population(data_path):
    """Read population data for India from a CSV file.

    Args:
        data_path (str): Path to the CSV file containing population data.

    Returns:
        dict[int, float]: Dictionary mapping years to India's population.

    Raises:
        FileNotFoundError: If the specified CSV file does not exist.
        KeyError: If required CSV columns ('country', 'year', 'population') are missing.
    """
    country = "india"
    year_population = {}
    with open(data_path, mode="r", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        for row in reader:
            get_country = row["country"].strip().lower()
            get_population = float(row["population"])
            year = int(row["year"])
            if get_country == country:
                year_population[year] = get_population
    return year_population


if __name__ == "__main__":
    year_population_dict = india_population(data_path=DATA_CSV)
    years = list(year_population_dict.keys())
    population = list(year_population_dict.values())
    plot(
        years,
        population,
        title="India Population over Years",
        x_label="Years",
        y_label="Population",
        xticks=years[::1],
        path="outputs/q01_india_pop",
    )
