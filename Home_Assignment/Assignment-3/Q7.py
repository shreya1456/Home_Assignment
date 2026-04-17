"""Write a program to create a class called Staff with attributes such as: emp_id, full_name, address, phone_number, marital_status, dependents, and salary. Instantiate this class for multiple staff members and write the data into a file “staff.csv”. The program should also allow the user to view the list of staff and their details. Use the concept of try/except in the program"""
import csv
import os

# Staff class
class Staff:
    def __init__(self, emp_id, full_name, address, phone_number, marital_status, dependents, salary):
        self.emp_id = emp_id
        self.full_name = full_name
        self.address = address
        self.phone_number = phone_number
        self.marital_status = marital_status
        self.dependents = dependents
        self.salary = salary

    def to_list(self):
        return [self.emp_id, self.full_name, self.address, self.phone_number,
                self.marital_status, self.dependents, self.salary]

    def display(self):
        print(f"\nEmp ID        : {self.emp_id}")
        print(f"Full Name     : {self.full_name}")
        print(f"Address       : {self.address}")
        print(f"Phone Number  : {self.phone_number}")
        print(f"Marital Status: {self.marital_status}")
        print(f"Dependents    : {self.dependents}")
        print(f"Salary        : {self.salary}")

# File name
file_name = "staff.csv"

# Check if file exists, if not, write header
if not os.path.isfile(file_name):
    try:
        with open(file_name, "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(["emp_id", "full_name", "address", "phone_number",
                             "marital_status", "dependents", "salary"])
    except Exception as e:
        print("Error creating file:", e)

# Main loop
while True:
    print("\n1. Add Staff")
    print("2. View Staff")
    print("3. Exit")
    print("4. Delete Staff")
    choice = input("Enter your choice: ")

    if choice == "1":
        try:
            emp_id = input("Enter Emp ID: ")
            full_name = input("Enter Full Name: ")
            address = input("Enter Address: ")
            phone_number = input("Enter Phone Number: ")
            marital_status = input("Enter Marital Status: ")
            dependents = input("Enter Number of Dependents: ")
            salary = input("Enter Salary: ")

            staff = Staff(emp_id, full_name, address, phone_number, marital_status, dependents, salary)

            # Using append staff to CSV
            with open(file_name, "a", newline="") as file:
                writer = csv.writer(file)
                writer.writerow(staff.to_list())

            print(f"Staff '{full_name}' added successfully!")

        except Exception as e:
            print("Error adding staff:", e)

    elif choice == "2":
        try:
            with open(file_name, "r") as file:
                reader = csv.reader(file)
                rows = list(reader)
                if len(rows) == 1:
                    print("No staff data available.")
                    continue

                # Printing header with spacing
                header = rows[0]
                print("\n{:<10} {:<20} {:<20} {:<15} {:<15} {:<10} {:<10}".format(*header))
                print("-"*100)

                # Printing staff details
                for row in rows[1:]:
                    print("{:<10} {:<20} {:<20} {:<15} {:<15} {:<10} {:<10}".format(*row))

        except Exception as e:
            print("Error reading file:", e)

    elif choice == "3":
        print("Exiting program.")
        break

    elif choice == "4":
        try:
            emp_id_del = input("Enter Emp ID to delete: ")
            with open(file_name, "r") as file:
                reader = csv.reader(file)
                rows = list(reader)

            new_rows = [rows[0]]  
            deleted = False

            for row in rows[1:]:
                if row[0] != emp_id_del:
                    new_rows.append(row)
                else:
                    deleted = True

            if deleted:
                with open(file_name, "w", newline="") as file:
                    writer = csv.writer(file)
                    writer.writerows(new_rows)
                print(f"Staff with Emp ID '{emp_id_del}' deleted successfully!")
            else:
                print(f"No staff found with Emp ID '{emp_id_del}'.")

        except Exception as e:
            print("Error deleting staff:", e)

    else:
        print("Invalid choice. Enter 1, 2, 3, or 4.")