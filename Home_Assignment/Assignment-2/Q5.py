"""Write a function that accepts a list of student names and returns the names sorted in reverse alphabetical order"""

def reverse_sort(names):
    return sorted(names, reverse=True)

students = ["Shreya", "Sapan", "Sumi", "Yugant", "Siddhant"]

print("Original:", students)
print("Sorted:", reverse_sort(students))