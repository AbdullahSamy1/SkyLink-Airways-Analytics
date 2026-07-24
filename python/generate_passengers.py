import pandas as pd
import random
from faker import Faker
fake = Faker()
passenger_data = []
number_of_passengers = 5000
for i in range(1, number_of_passengers, + 1):
    first_name = fake.first_name()
    last_name = fake.last_name()
    gender = random.choice(["Male", "Female"])
    date_of_birth = fake.date_of_birth(minimum_age=18, maximum_age=80)
    nationality = fake.country()
    passport_number = fake.bothify(text="??#######")
    passenger_data.append([
        i,
        first_name,
        last_name,
        gender,
        date_of_birth,
        nationality,
        passport_number
    ])
df = pd.DataFrame(
    passenger_data,
    columns=[
             "Passenger_ID",
        "First_Name",
        "Last_Name",
        "Gender",
        "Date_of_Birth",
        "Nationality",
        "Passport_Number"
    ]
)
df.to_csv("Data/passengers.csv", index=False)
print("Tamm")