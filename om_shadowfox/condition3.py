
australia = ["Sydney", "Melbourne", "Brisbane", "Perth"]
uae = ["Dubai", "Abu Dhabi", "Sharjah", "Ajman"]
india = ["Mumbai", "Bangalore", "Chennai", "Delhi"]

city_to_country = {}

for city in australia:
    city_to_country[city] = "Australia"
for city in uae:
    city_to_country[city] = "UAE"
for city in india:
    city_to_country[city] = "India"

city1 = input("Enter the first city: ").strip()
city2 = input("Enter the second city: ").strip()

if city1 in city_to_country and city2 in city_to_country:
    country1 = city_to_country[city1]
    country2 = city_to_country[city2]
    
    if country1 == country2:
        print(f"Both cities are in {country1}")
    else:
        print("They don't belong to the same country")
else:
    print("One or both cities are not in our list.")
