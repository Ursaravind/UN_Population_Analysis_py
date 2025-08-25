import csv
from bar_plots import plot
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

def asian_pop_2014(data_path):
    asian_pop = {}
    year = 2014
    with open(data_path,mode="r") as fp:
        reader = csv.DictReader(fp)
        for row in reader:
            get_country = row['country']
            get_year = int(row['year'])
            if get_country in asian_countries:
                if year == get_year:
                    population = row['population']
                    asian_pop[get_country] = float(population) 
                
    return asian_pop

asian_population = asian_pop_2014(data_path=data_csv)
 
asian_countries = asian_population.keys()
poulation_of_2014 = asian_population.values()


plot(x_bar=asian_countries,
     y_bar=poulation_of_2014,
     x_label="ASIAN Countries",
     y_label="Population",
     title="ASIAN Countries Population of year [2014]",
     path="outputs/q02_2014_ASIAN_pop"
     )     