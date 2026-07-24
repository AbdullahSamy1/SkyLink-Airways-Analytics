import pandas as pd 
import random
aircraft_data = []
manufacturers = ["Airbus", "Boing", "Embraer"]
models = {
"Airbus": ["A320", "A321", "A330"],
"Boing": ["737-800", "737 MAX 8", "787-9"],
"Embraer": ["E190","E195"]
}
for i in range(1, 61):           
    manufacturer = random.choice(manufacturers)
    model = random.choice(models[manufacturer])
    capacity = random.choice([100, 150, 180, 220, 300])

    registration = f"A6-{1000 + i}"

    status = random.choice(["Active", "Maintenance"])

    aircraft_data.append([
    i,
    registration,
    manufacturer,
    model,
    capacity,
    status
    ])
df = pd.DataFrame(
    aircraft_data,
    columns=[
        "Aircraft_ID",
        "Registration_Number",
        "Manufacturer",
        "Model",
        "Capacity",
        "Status"
    ]
)

df.to_csv("Data/aircraft.csv", index=False)

print("Aircraft data generated successfully!")