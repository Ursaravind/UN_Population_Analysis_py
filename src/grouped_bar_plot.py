import matplotlib.pyplot as plt


def plot(population_data, asian_countries, years, path=""):
    num_of_countries = len(asian_countries)
    bar_width = 0.8 / num_of_countries

    # Create a list of positions for each year group
    year_positions = list(range(len(years)))

    for i, country in enumerate(asian_countries):
        population = [population_data[year].get(country, 0) for year in years]
        x_positions = [pos + i * bar_width for pos in year_positions]
        plt.bar(x_positions, population, bar_width, label=country)

    plt.title("Population of Asian Countries (2004-2014)", fontweight="bold",loc='left')
    plt.xlabel("Years")
    plt.ylabel("Population")
    
    plt.savefig(path)
    group_center = (num_of_countries / 2 - 0.5) * bar_width
    plt.xticks([pos + group_center for pos in year_positions], years, rotation=45)
    plt.legend()
    plt.show()
