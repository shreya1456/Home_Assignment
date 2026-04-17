"""Write a program to read a file “records.csv” and display its contents. The fields to read are: student_name, roll_no, program, year, and group"""
import csv

# Opening CSV file in read mode
with open("records.csv", mode="r") as file:
    csv_reader = csv.DictReader(file)

    print("Student Records:\n")
    
    # Iterate 
    for row in csv_reader:
        print("Name   :", row["student_name"])
        print("Roll No:", row["roll_no"])
        print("Program:", row["program"])
        print("Year   :", row["year"])
        print("Group  :", row["group"])
        print("-" * 30)