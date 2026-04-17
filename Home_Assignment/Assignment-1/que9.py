"""Write a menu-driven program that repeatedly asks the user for numbers and computes
the separate sums of positive and negative numbers. Continue until the user chooses
to exit the program"""

p_sum = 0
n_sum = 0

while True:
    print("\n1. Enter Number")
    print("2. Exit")
    choice = int(input("Choose option: "))

    if choice == 1:
        num = float(input("Enter number: "))
        if num > 0:
            p_sum += num
        elif num < 0:
            n_sum += num
    elif choice == 2:
        break
    else:
        print("Invalid choice!")

print("Sum of positive numbers:", p_sum)
print("Sum of negative numbers:", n_sum)
