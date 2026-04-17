"""Write a program to take a list of numbers as input from the user (at least 12 elements). Sort the list and perform slicing operations to extract elements between index ranges such as 3–6, 6–9, 4–10. """

# Takeing input
numbers = list(map(int, input("Enter at least 12 numbers separated by space: ").split()))

# Checking minimum length
if len(numbers) < 12:
    print("Error: Please enter at least 12 numbers.")
else:
    # Sorting the list
    numbers.sort()
    print("\nSorted List:", numbers)

    # Slicing operations
    print("Elements from index 3 to 6:", numbers[3:7])
    print("Elements from index 6 to 9:", numbers[6:10])
    print("Elements from index 4 to 10:", numbers[4:11])