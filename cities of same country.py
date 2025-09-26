# check if two cities belong to the same country

#  countries and their cities
countries = {
    "Australia": ["sydney", "melbourne", "brisbane", "perth"],
    "UAE":       ["dubai", "abu dhabi", "sharjah", "ajman"],
    "India":     ["mumbai", "bangalore", "chennai", "delhi"],
}

def find_country(city_name):
    city_key = city_name.strip().lower()  
    for country, cities in countries.items():
        if city_key in cities:
            return country
    return None  

# user gives input of two cities
city1_input = input("Enter the first city: ")
city2_input = input("Enter the second city: ")

# check wheather they belong to the same country
country1 = find_country(city1_input)
country2 = find_country(city2_input)

if country1 is None:
    print(f"'{city1_input}' not found in the lists")
elif country2 is None:
    print(f"'{city2_input}' not found in the lists")
elif country1 == country2:
    print(f"Both cities are in {country1}")
else:
    print("They don't belong to the same country")
