"""Write a function that takes a list of numbers as input and returns a dictionary showing how many times each number occurs in the list. Test this function with at least three different lists"""

def frequency_counter(numbers):
    freq = {}
    for num in numbers:
        freq[num] = freq.get(num, 0) + 1
    return freq

list1 = [1, 2, 2, 3, 3, 3, 4]
list2 = [10, 20, 10, 30, 20, 10, 40]
list3 = [5, 5, 5, 5, 9, 9, 1]

print("List 1:", frequency_counter(list1))
print("List 2:", frequency_counter(list2))
print("List 3:", frequency_counter(list3))