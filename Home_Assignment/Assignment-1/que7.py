"""Write a program to find all numbers between 1000 and 2500 (inclusive) that are
divisible by 9 but not by 6. Extend the program so that the range limits (1000 and 2500)
can also be entered by the user. """

start = int(input("Enter start: "))
end = int(input("Enter end: "))

for num in range(start, end + 1):
    if num % 9 == 0 and num % 6 != 0:
        print(num)
