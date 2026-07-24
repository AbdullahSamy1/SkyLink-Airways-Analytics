import pandas as pd
import random
airport_data = []
airports = [
    ["DXB", "Dubai International", "Dubai", "UAE"],
    ["AUH", "Abu Dhabi International", "Abu Dhabi", "UAE"],
    ["SHJ", "Sharjah International", "Sharjah", "UAE"],
    ["CAI", "Cairo International", "Cairo", "Egypt"],
    ["JED", "King Abdulaziz International", "Jeddah", "Saudi Arabia"],
    ["RUH", "King Khalid International", "Riyadh", "Saudi Arabia"],
    ["DOH", "Hamad International", "Doha", "Qatar"],
    ["LHR", "Heathrow", "London", "UK"],
    ["CDG", "Charles de Gaulle", "Paris", "France"],
    ["JFK", "John F. Kennedy International", "New York", "USA"]
]
for i, airport in enumerate(airports, start=1):
    code = airport[0]
    name = airport[1]
    city = airport[2]
    country = airport[3]
    airport_data.append([
    i,
    code,
    name,
    city,
    country
    ])
df = pd.DataFrame(
    airport_data,
    columns=["Airport_ID",
             "Code",
             "Airport_Name",
             "City",
             "Country"
    ]
)
df.to_csv("Data/airports.csv", index=False) 
print("Airports CSV created successfully!")