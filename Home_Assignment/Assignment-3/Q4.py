"""Write a program that reads from one file and copies the content into another file. The input and output file names should be entered by the user. Use try/except to handle exceptions. Display an error message if the input file does not exist, and also if the output file already exists"""

import os

input_file = input("Enter the input file name: ")
output_file = input("Enter the output file name: ")

try:
    # Check input file exist?
    if not os.path.isfile(input_file):
        raise FileNotFoundError(f"Input file '{input_file}' does not exist.")
    
    # Check output file exist?
    if os.path.exists(output_file):
        raise FileExistsError(f"Output file '{output_file}' already exists. Won't overwrite.")
    
    # Open both input and output files
    with open(input_file, 'r') as infile, open(output_file, 'w') as outfile:
        for line in infile:
            outfile.write(line)
    
    print(f"Contents copied successfully from '{input_file}' to '{output_file}'.")

except FileNotFoundError as e:
    print("Error:", e)

except FileExistsError as e:
    print("Error:", e)

except Exception as e:
    print("An error occurred:", e)