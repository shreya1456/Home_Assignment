"""Write a program to input two matrices of compatible dimensions and perform operations such as addition, subtraction, and multiplication using NumPy. Ensure that dimension compatibility is validated before performing the operations. If the matrix sizes are mismatched, raise a proper exception. """

import numpy as np

try:
    # Inputing dimensions for first matrix
    r1 = int(input("Enter rows of Matrix A: "))
    c1 = int(input("Enter columns of Matrix A: "))

    print("Enter elements of Matrix A:")
    A = []
    for i in range(r1):
        row = list(map(int, input().split()))
        if len(row) != c1:
            raise ValueError("Invalid number of elements in a row of Matrix A.")
        A.append(row)

    # Inputing dimensions for second matrix
    r2 = int(input("\nEnter rows of Matrix B: "))
    c2 = int(input("Enter columns of Matrix B: "))

    print("Enter elements of Matrix B:")
    B = []
    for i in range(r2):
        row = list(map(int, input().split()))
        if len(row) != c2:
            raise ValueError("Invalid number of elements in a row of Matrix B.")
        B.append(row)

    # Converting to NumPy arrays
    A = np.array(A)
    B = np.array(B)

    print("\nMatrix A:\n", A)
    print("\nMatrix B:\n", B)

    # Doing Addition & Subtraction and checking
    if A.shape == B.shape:
        print("\nAddition:\n", A + B)
        print("\nSubtraction:\n", A - B)
    else:
        raise ValueError("Addition/Subtraction not possible: Matrices must have same dimensions.")

    # Checking Multiplication 
    if c1 == r2:
        print("\nMultiplication:\n", np.dot(A, B))
    else:
        raise ValueError("Multiplication not possible: Columns of A must equal rows of B.")

except Exception as e:
    print("Error:", e)