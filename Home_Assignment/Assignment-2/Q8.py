"""Write a program to accept a list of numbers from the user and return a new list with all duplicates removed and the numbers sorted in ascending order"""

def remove_duplicates(numbers):
    return sorted(set(numbers))

numbers = list(map(int, input("Enter numbers separated by spaces: ").split()))
print("Result:", remove_duplicates(numbers))