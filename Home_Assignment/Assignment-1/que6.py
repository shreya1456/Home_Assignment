"""Write a program to display all prime numbers within a user-defined range. Additionally,
print the count of prime numbers in that range along with their sum."""

start = int(input("Enter start: "))
end = int(input("Enter end: "))

count = 0
total = 0

for num in range(start, end + 1):
    if num > 1:
        is_prime = True
        for i in range(2, int(num**0.5) + 1):
            if num % i == 0:
                is_prime = False
                break
        if is_prime:
            print(num, end=" ")
            count += 1
            total += num

print("\n Count:", count)
print("Sum:", total)

