"""Write a program to create a class called Dish with attributes such as: dish_id, dish_name, ingredients, and instructions. Create another class called Cookbook to manage a collection of dishes"""

# Dish class
class Dish:
    def __init__(self, dish_id, dish_name, ingredients, instructions):
        self.dish_id = dish_id
        self.dish_name = dish_name
        self.ingredients = ingredients
        self.instructions = instructions

    def display(self):
        print(f"\nDish ID       : {self.dish_id}")
        print(f"Dish Name     : {self.dish_name}")
        print(f"Ingredients   : {self.ingredients}")
        print(f"Instructions  : {self.instructions}")

# Cookbook class
class Cookbook:
    def __init__(self):
        self.dishes = []  # listing to store Dish objects

    def add_dish(self, dish):
        self.dishes.append(dish)
        print(f"Dish '{dish.dish_name}' added successfully!")

    def show_all_dishes(self):
        if not self.dishes:
            print("No dishes in the cookbook.")
            return
        print("\n=== All Dishes in Cookbook ===")
        for dish in self.dishes:
            dish.display()

cookbook = Cookbook()

# Takeing input from user for one dish
dish_id = input("Enter dish ID: ")
dish_name = input("Enter dish name: ")
ingredients = input("Enter ingredients: ")
instructions = input("Enter instructions: ")

# Creating Dish object
dish = Dish(dish_id, dish_name, ingredients, instructions)

# Adding to Cookbook
cookbook.add_dish(dish)

# Displaying all dishes
cookbook.show_all_dishes()