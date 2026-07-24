import pandas  as pd 
import random
from datetime import datetime, timedelta
bookings_data = []
number_of_booking = 8000
for i in range(1, number_of_booking, + 1):
    passenger_id = random.randint(1, 5000)
    flight_id = random.randint(1, 5000)
    booking_date = datetime(2024, 1, 1) + timedelta(
        days=random.randint(0, 365)
    )
    seat_number = f"{random.randint(1, 60)}{random.choice(['A', 'B', 'C', 'D', 'E', 'F'])}"
    ticket_class = random.choice([
        "Economy",
        "Business",
        "First"
    ])
    ticket_price = random.randint(300, 5000)
    bookings_data.append([
    i,
    passenger_id,
    flight_id,
    booking_date,
    seat_number,
    ticket_class,
    ticket_price
    ])
df = pd.DataFrame(
    bookings_data,
    columns=[
        "Booking_ID",
        "Passenger_ID",
        "Flight_ID",
        "Booking_Date",
        "Seat_Number",
        "Ticket_Class",
        "Ticket_Price"
    ]
)
df.to_csv("Data/bookings.csv", index=False)
print("Bookings CSV created successfully!")