"""6.Read the data from the file “health_data.csv” into a Pandas DataFrame. Add 2 new columns: BMI and Health_Status. Populate these columns using the following conditions- 
(20 marks)
1. BMI = Weight / Height
2. Health_Status is based on BMI values:
3. BMI < 18.5 : Underweight
4. 18.5 ≤ BMI ≤ 24.9 : Healthy range
5. 25 ≤ BMI ≤ 29.9 : Overweight risk
6. 30 ≤ BMI ≤ 34.9 : High risk of diabetes/heart disease
7. BMI ≥ 40 : Critical health condition"""

import pandas as pd

try:
    # Read CSV file
    data = pd.read_csv("health_data.csv")

    # Calculate BMI
    data['BMI'] = data['weight'] / data['height']

    # Function to assign health status
    def get_health_status(bmi):
        if bmi < 18.5:
            return "Underweight"
        elif 18.5 <= bmi <= 24.9:
            return "Healthy range"
        elif 25 <= bmi <= 29.9:
            return "Overweight risk"
        elif 30 <= bmi <= 34.9:
            return "High risk of diabetes/heart disease"
        elif bmi >= 40:
            return "Critical health condition"
        else:
            return "Undefined"

    # Apply function to create new column
    data['Health_Status'] = data['BMI'].apply(get_health_status)

    # Display updated data
    print(data)

except Exception as e:
    print("Error:", e)
    