'''
Problem 4: Character Category Counter

Take a string from the user.

Analyze every character and count:

Uppercase letters
Lowercase letters
Digits
Spaces
Other characters
Example:

Enter text: Python 3.14!

Uppercase Letters: 1
Lowercase Letters: 5
Digits: 3
Spaces: 1
Other Characters: 2 '''

text=input()

upper_count=0
lower_count=0
digit_count=0
space_count=0
other_count=0

for char in text:
    if char.isupper():
        upper_count+=1
    elif char.islower():
        lower_count+=1
    elif char.isdigit():
        digit_count+=1
    elif char.isspace():
        space_count+=1
    else:
        other_count+=1

print("Uppercase Letters:",upper_count)
print("Lowercase Letters:",lower_count)
print("Digits:",digit_count)
print("Spaces:",space_count)
print("Other Characters:",other_count)
