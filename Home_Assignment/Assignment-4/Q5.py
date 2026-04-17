"""5.Write a program to read the CSV file “health_data.csv” using Pandas and plot the data using Matplotlib. Create scatter plots for the following relationships:
1. weight vs height
2. age vs weight
3. height vs age
4. gender vs height
5. gender vs weight"""

import pandas as pd
import matplotlib.pyplot as plt

try:
    # Read CSV file
    data = pd.read_csv("health_data.csv")

    # Display first few rows (optional sanity check)
    print(data.head())

    # 1. Weight vs Height
    plt.figure()
    plt.scatter(data['weight'], data['height'])
    plt.xlabel("Weight")
    plt.ylabel("Height")
    plt.title("Weight vs Height")
    plt.show()

    # 2. Age vs Weight
    plt.figure()
    plt.scatter(data['age'], data['weight'])
    plt.xlabel("Age")
    plt.ylabel("Weight")
    plt.title("Age vs Weight")
    plt.show()

    # 3. Height vs Age
    plt.figure()
    plt.scatter(data['height'], data['age'])
    plt.xlabel("Height")
    plt.ylabel("Age")
    plt.title("Height vs Age")
    plt.show()

    # 4. Gender vs Height
    plt.figure()
    plt.scatter(data['gender'], data['height'])
    plt.xlabel("Gender")
    plt.ylabel("Height")
    plt.title("Gender vs Height")
    plt.show()

    # 5. Gender vs Weight
    plt.figure()
    plt.scatter(data['gender'], data['weight'])
    plt.xlabel("Gender")
    plt.ylabel("Weight")
    plt.title("Gender vs Weight")
    plt.show()

except Exception as e:
    print("Error:", e)
