'''
Problem 5: Bus Seat Availability Manager

Start with:

seats = [
    "Available",
    "Booked",
    "Available",
    "Available",
    "Booked",
    "Available",
    "Booked",
    "Available"
]
Display all seat numbers with their current status.

Example:

Seat 1: Available
Seat 2: Booked
Seat 3: Available
...
Then ask the user to enter a seat number.

If the selected seat is available, display:

Seat booked successfully.
Change the value from:

Available
to:

Booked
If the seat is already booked, display:

Seat is already booked.
Finally, display:

Total Seats:
Booked Seats:
Available Seats: '''

seats = [
    "Available",
    "Booked",
    "Available",
    "Available",
    "Booked",
    "Available",
    "Booked",
    "Available"
]

for i in range(len(seats)):
    print("Seat",i+1,":",seats[i])

seat_number=int(input())

if seats[seat_number-1]=="Available":
    seats[seat_number-1]="Booked"
    print("Seat booked successfully.")
else:
    print("Seat is already booked.")

print("Total Seats:",len(seats))
print("Booked Seats:",seats.count("Booked"))
print("Available Seats:",seats.count("Available"))