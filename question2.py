'''
Problem 2: Movie Ticket Booking Summary

Take the following details from the user:

Customer name
Age
Number of tickets
Ticket price rules:

Age below 12      → ₹120 per ticket
Age 12 to 59      → ₹200 per ticket
Age 60 or above   → ₹150 per ticket
If the customer buys 5 or more tickets, provide a 10% discount on the total amount.

Display:

Customer Name
Ticket Price
Number of Tickets
Total Before Discount
Discount
Final Amount  '''

name=input()
age=int(input())
num_of_tickets=int(input())

if age<12:
    price=120
elif age>=12 and age<=59:
    price=200
else:
    price=150

total_before_discount=price*num_of_tickets
discount=0
if num_of_tickets>=5:
    discount=total_before_discount*0.1
    final_amount=total_before_discount-discount
else:
    final_amount=total_before_discount
    
print("Customer Name:",name)
print("Ticket Price:",price)
print("Number of Tickets:",num_of_tickets)
print("Total Before Discount:",total_before_discount)
print("Discount:",discount)
print("Final Amount:",final_amount)
