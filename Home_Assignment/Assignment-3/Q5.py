"""Create a class Learner with the  attributes: roll_no, full_name, address, enrollment_year, program, and group. Instantiate an object of the class to take input for all attributes and display the details. """

# Defining the class
class Learner:
    def __init__(self, roll_no, full_name, address, enrollment_year, program, group):
        self.roll_no = roll_no
        self.full_name = full_name
        self.address = address
        self.enrollment_year = enrollment_year
        self.program = program
        self.group = group

    def display(self):
        print("\nLearner Details:")
        print("Roll No        :", self.roll_no)
        print("Full Name      :", self.full_name)
        print("Address        :", self.address)
        print("Enrollment Year:", self.enrollment_year)
        print("Program        :", self.program)
        print("Group          :", self.group)

roll_no = input("Enter roll number: ")
full_name = input("Enter full name: ")
address = input("Enter address: ")
enrollment_year = input("Enter enrollment year: ")
program = input("Enter program: ")
group = input("Enter group: ")

# Creating object
learner = Learner(roll_no, full_name, address, enrollment_year, program, group)

# Displaying details
learner.display()