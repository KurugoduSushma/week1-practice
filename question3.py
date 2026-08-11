'''

Problem 3: Multiplication Pattern Analyzer

Take a number n from the user.

Print its multiplication table from 1 to 10.

For every result, also display whether the result is even or odd.

Example:

Enter number: 7

7 x 1 = 7 - Odd
7 x 2 = 14 - Even
7 x 3 = 21 - Odd
7 x 4 = 28 - Even
...
7 x 10 = 70 - Even
At the end, display:

Even Results: 5
Odd Results: 5 '''

n=int(input())

even_count=0
odd_count=0

for i in range(1,11):
    result=n*i
    if result%2==0:
        even_count+=1
    else:
        odd_count+=1
    print(n,"x",i,"=",result,"-","Even" if result%2==0 else "Odd")

print("Even Results:",even_count)
print("Odd Results:",odd_count)