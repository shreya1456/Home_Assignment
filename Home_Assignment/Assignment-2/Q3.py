"""Write a program to create a function that accepts one string as input and checks whether it is Armstrong or not. Display the output neatly"""

def is_armstrong(s):
    n = len(s)
    total = sum(int(d) ** n for d in s)
    
    if total == int(s):
        print(f"  {s} IS an Armstrong number")
    else:
        print(f"  {s} is NOT an Armstrong number")

s = input("Enter a number: ")
is_armstrong(s)