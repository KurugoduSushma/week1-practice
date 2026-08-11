'''
Problem 1: Parking Fee Calculator

Write a Python program that calculates the parking charge based on the number of hours a vehicle was parked.

Parking charges:

Up to 2 hours      → ₹30 per hour
3 to 5 hours       → ₹25 per hour
More than 5 hours  → ₹20 per hour
If the parking charge exceeds ₹150, add a service charge of ₹20.

Example:

Enter parking hours: 6

Parking Charge: ₹120
Service Charge: ₹0
Final Amount: ₹120


'''

time=int(input())

if time>=1 and time<=2:
    charge=time*30
elif time>=3 and time<=5:
    charge=time*25
else:
    charge=time*20

print("Charge:",charge)

if charge>150:
    charge=charge+20

print("Charge:",charge)
print("Service Charge:",charge)
print("Final Amount:",charge)