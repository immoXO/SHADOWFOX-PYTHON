# Identifing the cities of the particular countries

# lists of cities per country 
Australia = ["Sydney", "Melbourne", "Brisbane", "Perth"]
UAE       = ["Dubai", "Abu Dhabi", "Sharjah", "Ajman"]
India     = ["Mumbai", "Bangalore", "Chennai", "Delhi"]

# Input given by the user for a city and normalize the input
city = input("Enter a city name: ").strip().title()

# check which list contains the city and print the country
if city in Australia:
    print("Australia")
elif city in UAE:
    print("UAE")
elif city in India:
    print("India")
else:
    print("City not found in the lists")
