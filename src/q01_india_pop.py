import csv
from bar_plots import plot

data_csv = "/home/aravindkumar/Desktop/UN_Population/data/country_pop.csv"
def india_population(data_path):
    country = "india"
    year_population_india = {}
    with open(data_path,mode="r") as fp:
        reader = csv.DictReader(fp)
        for row in reader:
            get_country = row['country'].strip().lower()
            get_population = float(row['population'])
            year = int(row['year'])
            if get_country == country:
                year_population_india[year] = get_population
    return year_population_india

year_population_india = india_population(data_path=data_csv)
years = list(year_population_india.keys())
population = list(year_population_india.values())
plot(years,
     population,
     title="India Population over Years",
     x_label="Years",
     y_label="Population",
     xticks=years[::1],
     path="outputs/q01_india_pop"
     
     )
