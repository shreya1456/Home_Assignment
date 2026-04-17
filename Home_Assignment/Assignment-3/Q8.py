"""Write a program to design a basic library management system with functionalities such as: borrow a book, return a book, and search for a book. Use OOP concepts to create necessary classes and apply OOP features (like encapsulation/inheritance if applicable). For storing book details, use file handling along with exception handling"""

import csv
import os

# Book class
class Book:
    def __init__(self, book_id, title, author, available=True):
        self.book_id = book_id
        self.title = title
        self.author = author
        self.available = available  # True if not borrowed

    def to_list(self):
        return [self.book_id, self.title, self.author, str(self.available)]

# Library class
class Library:
    def __init__(self, filename="books.csv"):
        self.filename = filename
        # Creating file with header if it doesn't exist
        if not os.path.isfile(self.filename):
            try:
                with open(self.filename, "w", newline="") as file:
                    writer = csv.writer(file)
                    writer.writerow(["book_id", "title", "author", "available"])
            except Exception as e:
                print("Error creating file:", e)

    # Adding a book to the library
    def add_book(self, book):
        try:
            with open(self.filename, "a", newline="") as file:
                writer = csv.writer(file)
                writer.writerow(book.to_list())
            print(f"Book '{book.title}' added successfully!")
        except Exception as e:
            print("Error adding book:", e)

    # Displaying all books
    def display_books(self):
        try:
            with open(self.filename, "r") as file:
                reader = csv.reader(file)
                rows = list(reader)
                if len(rows) == 1: 
                    print("No books available.")
                    return

                # Printing header as a table
                header = rows[0]
                print("\n{:<10} {:<30} {:<20} {:<10}".format(*header))
                print("-"*75)

                # Printing all book details
                for row in rows[1:]:
                    print("{:<10} {:<30} {:<20} {:<10}".format(*row))

        except Exception as e:
            print("Error reading file:", e)

    # Borrowing a book
    def borrow_book(self, book_id):
        try:
            books = []
            found = False
            with open(self.filename, "r") as file:
                reader = csv.reader(file)
                books = list(reader)

            for i in range(1, len(books)):
                if books[i][0] == book_id:
                    found = True
                    if books[i][3] == "True":
                        books[i][3] = "False"
                        print(f"You have borrowed '{books[i][1]}'.")
                    else:
                        print(f"'{books[i][1]}' is already borrowed.")
                    break
            if not found:
                print("Book not found.")

            # Saveing updated list
            with open(self.filename, "w", newline="") as file:
                writer = csv.writer(file)
                writer.writerows(books)

        except Exception as e:
            print("Error borrowing book:", e)

    # Returning a book
    def return_book(self, book_id):
        try:
            books = []
            found = False
            with open(self.filename, "r") as file:
                reader = csv.reader(file)
                books = list(reader)

            for i in range(1, len(books)):
                if books[i][0] == book_id:
                    found = True
                    if books[i][3] == "False":
                        books[i][3] = "True"
                        print(f"You have returned '{books[i][1]}'.")
                    else:
                        print(f"'{books[i][1]}' was not borrowed.")
                    break
            if not found:
                print("Book not found.")

            # Saveing updated list
            with open(self.filename, "w", newline="") as file:
                writer = csv.writer(file)
                writer.writerows(books)

        except Exception as e:
            print("Error returning book:", e)

    # Searching for a book
    def search_book(self, title):
        try:
            found = False
            with open(self.filename, "r") as file:
                reader = csv.reader(file)
                rows = list(reader)
                next(reader)  # skip header

                # Prepare header for table
                header = rows[0]
                print("\nSearch Results:")
                print("{:<10} {:<30} {:<20} {:<10}".format(*header))
                print("-"*75)

                for row in rows[1:]:
                    if title.lower() in row[1].lower():
                        print("{:<10} {:<30} {:<20} {:<10}".format(*row))
                        found = True

            if not found:
                print("Book not found.")

        except Exception as e:
            print("Error searching book:", e)

#Main Program 
library = Library()

while True:
    print("\n--- Library Menu ---")
    print("1. Add Book")
    print("2. Borrow Book")
    print("3. Return Book")
    print("4. Search Book")
    print("5. Display All Books")
    print("6. Exit")
    choice = input("Enter your choice: ")

    if choice == "1":
        book_id = input("Enter Book ID: ")
        title = input("Enter Title: ")
        author = input("Enter Author: ")
        book = Book(book_id, title, author)
        library.add_book(book)

    elif choice == "2":
        book_id = input("Enter Book ID to borrow: ")
        library.borrow_book(book_id)

    elif choice == "3":
        book_id = input("Enter Book ID to return: ")
        library.return_book(book_id)

    elif choice == "4":
        title = input("Enter book title to search: ")
        library.search_book(title)

    elif choice == "5":
        library.display_books()

    elif choice == "6":
        print("Exiting program.")
        break

    else:
        print("Invalid choice. Enter 1-6.")
