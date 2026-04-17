"""Write a program to ask details of 3 movies (title, director, release year, rating). Store them in a dictionary and display the information in a well-formatted manner"""

movies = {}

for i in range(1, 4):
    print(f"\nEnter details for Movie {i}:")
    title = input("Title: ")
    director = input("Director: ")
    year = input("Release Year: ")
    rating = input("Rating: ")
    
    movies[title] = {
        "Director": director,
        "Release Year": year,
        "Rating": rating
    }

for title, details in movies.items():
    print(f"\nTitle      : {title}")
    for key, value in details.items():
        print(f"{key:<11}: {value}")


        