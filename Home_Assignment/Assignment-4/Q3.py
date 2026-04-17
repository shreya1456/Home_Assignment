"""Create an array of random integers using NumPy, sort it, and reshape it into a matrix of valid dimensions. (For example, if you have an array of size 1 × 12, reshape it into 3 × 4 or 4 × 3.)
[Hint: Use the reshape(row, column) method in NumPy.] """

import numpy as np

# Creating random array of size 12
arr = np.random.randint(1, 100, 12)
print("Original Array:", arr)

# Sorting the array
arr_sorted = np.sort(arr)
print("Sorted Array:", arr_sorted)

# Reshapeing into 3x4 matrix
matrix = arr_sorted.reshape(3, 4)
print("\nReshaped Matrix (3x4):\n", matrix)