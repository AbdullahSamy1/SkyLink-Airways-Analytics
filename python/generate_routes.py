import pandas as pd
import random
routes_data  =[]
routes = [
        ["DXB", "CAI", 2420, 210],
    ["DXB", "RUH", 870, 120],
    ["DXB", "DOH", 390, 70],
    ["CAI", "JED", 1210, 120],
    ["CAI", "RUH", 1630, 150],
    ["RUH", "JED", 850, 90],
    ["DOH", "LHR", 5240, 420],
    ["LHR", "CDG", 340, 75],
    ["CDG", "JFK", 5840, 480],
    ["JFK", "DXB", 11000, 720]
]
for i, route in enumerate(routes, start=1):
    origin = route[0]
    destination = route[1]
    distance = route[2]
    flight_time = route[3]
    status = random.choice(["Active", "Suspended"])
    routes_data.append([
        i,
        origin,
        destination,
        distance,
        flight_time,
        status
    ])  
df = pd.DataFrame(
    routes_data,
    columns=[
        "Route_ID",
        "Origin_Airport",
        "Destination_Airport",
        "Distance_KM",
        "Estimated_Flight_Time",
        "Status"
    ]
)
df.to_csv("Data/routes.csv", index=False)
print("تم يا ريص")