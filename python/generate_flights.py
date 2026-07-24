import pandas as pd
import random
from datetime import datetime, timedelta
flights_data = []
number_of_flights = 5000
for i in range(1, number_of_flights + 1):
    aircraft_id = random.randint(1, 60)
    route_id = random.randint(1, 10)
    departure_time = datetime(2025, 1, 1) + timedelta(
    minutes=random.randint(0, 365 * 24 * 60)
    )
    arrival_time = departure_time + timedelta(minutes=random.randint(60, 720))
    delay_minutes = random.randint(0, 180)
    passenger_count = random.randint(50, 350)
    flights_data.append([
        i,
        aircraft_id,
        route_id,
        departure_time,
        arrival_time,
        delay_minutes,
        passenger_count
    ])
df = pd.DataFrame(
    flights_data,
    columns=[
        "Flight_ID",
        "Aircraft_ID",
        "Route_ID",
        "Departure_Time",
        "Arrival_Time",
        "Delay_Minutes",
        "Passenger_Count"
    ]
)
df.to_csv("Data/flights.csv", index=False)
print("Done Ya Basha")