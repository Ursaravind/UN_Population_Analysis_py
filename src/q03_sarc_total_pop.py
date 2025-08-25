import csv
from bar_plots import plot
data_csv = "/home/aravindkumar/Desktop/UN_Population/data/country_pop.csv"

saarc_countries = [
    "Afghanistan",
    "Bangladesh",
    "Bhutan",
    "India",
    "Maldives",
    "Nepal",
    "Pakistan",
    "Sri Lanka",
]

def saarc_contry_population(data_path):
    population_by_year = {}

    with open(data_path, mode = "r") as fp:

        reader = csv.DictReader(fp) 
        
        for row in reader:
            country = row['country']
            population = float(row['population'])
            year = int(row['year'])
            if country in saarc_countries:
                population_by_year[year] = population_by_year.get(year,0)+population
    return population_by_year


saarc_total_population=saarc_contry_population(data_path=data_csv)
years = list(saarc_total_population.keys())
total_pop = list(saarc_total_population.values())
tick_years = years[::1]
plot(x_bar=list(years),
     y_bar=total_pop,
     x_label="Years",
     y_label="SAARC Total Population",
     title="SAARC Total Population from 1960-2023",
     xticks=tick_years,
     path="outputs/q03_saarc_country_population"
     )