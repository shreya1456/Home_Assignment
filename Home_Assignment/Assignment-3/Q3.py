"""Write a program to accept a list of integers from the user, perform addition, subtraction, multiplication, and division operations, and save the results into a file with the current date and time. The program should continue until the user decides to exit. When the user chooses to exit, the program should display the contents of the file in a neatly formatted way. """

from datetime import datetime

file_name = "results.txt"

while True:
    print("\nEnter numbers separated by space (or type 'exit' to quit):")
    user_input = input(">> ")

    if user_input.lower() == "exit":
        break

    # Converting input to list of integers
    numbers = list(map(int, user_input.split()))

    # Performing operations
    addition = sum(numbers)

    subtraction = numbers[0]
    for n in numbers[1:]:
        subtraction -= n

    multiplication = 1
    for n in numbers:
        multiplication *= n

    division = numbers[0]
    try:
        for n in numbers[1:]:
            division /= n
    except ZeroDivisionError:
        division = "Undefined (division by zero)"

    # Geting date and time correctly
    now = datetime.now().strftime("%Y-%m-%d %H:%M")

    with open(file_name, "a") as file:
        file.write(f"\nDate & Time: {now}\n")
        file.write(f"Numbers: {numbers}\n")
        file.write(f"Addition: {addition}\n")
        file.write(f"Subtraction: {subtraction}\n")
        file.write(f"Multiplication: {multiplication}\n")
        file.write(f"Division: {division}\n")
        file.write("-" * 40 + "\n")

print("\n===== FILE CONTENT =====")

with open(file_name, "r") as file:
    print(file.read())