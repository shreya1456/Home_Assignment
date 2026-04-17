"""1.Write a program to generate a NumPy array of numbers (e.g. [10, 20, 30, 40, 50]). Perform the following array operations:
a) Find the total sum of elements.
b) Calculate the mean value of the array.
c) Identify the largest and smallest values in the array."""

import numpy as np

# Create the NumPy array
arr = np.array([10, 20, 30, 40, 50])

# a) Total sum of elements
total_sum = np.sum(arr)
print("Total sum of array elements:", total_sum)

# b) Mean value of the array
mean_value = np.mean(arr)
print("Mean value of the array:", mean_value)

# c) Largest and smallest values in the array
largest = np.max(arr)
smallest = np.min(arr)
print("Largest value in the array:", largest)
print("Smallest value in the array:", smallest)