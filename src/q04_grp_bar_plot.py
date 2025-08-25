import csv
from grouped_bar_plot import plot

data_csv = "/home/aravindkumar/Desktop/UN_Population/data/country_pop.csv"
asian_countries = [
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
years = list(range(2004,2014+1))
def population_of_asian_countrys(data_path,years):
    
    population_data = {year:{} for year in years}
    with open(data_csv,mode = "r") as fp:
        reader = csv.DictReader(fp)
        for row in reader:
            country = row['country'].strip()
            year = int(row['year'])
            if country in asian_countries and year in years:
                population = int(float(row['population']))
                population_data[year][country] = population
    return population_data


population_data = population_of_asian_countrys(data_path=data_csv,years=years)
plot(population_data,asian_countries,years,path="outputs/q04_grouped_plot")