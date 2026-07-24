CREATE TABLE Bookings (
Booking_ID INT PRIMARY KEY,
Passenger_ID INT,
Flight_ID INT,
Booking_Date DATETIME,
Seat_Number VARCHAR(5),
Ticket_Class VARCHAR(30),
Ticket_Price INT
);