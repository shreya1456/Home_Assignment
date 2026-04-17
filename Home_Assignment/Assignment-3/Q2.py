"""Write a program to take user details as input and append them to the existing file “records.csv”. The fields to take input are: student_name, roll_no, program, year, and group"""

import csv

name = input("Enter name: ")
roll = input("Enter roll no: ")
program = input("Enter program: ")
year = input("Enter year: ")
group = input("Enter group: ")


with open("records.csv", "a", newline="") as file:
    writer = csv.writer(file)
    writer.writerow([name, roll, program, year, group])

print("Record added.")