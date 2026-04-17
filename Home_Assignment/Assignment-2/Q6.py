"""Write a function that accepts two parameters: a list of countries and the country to be searched. The function should return the index of the country if found. Otherwise, it should return the message “Not Found in List"""

def search_country(countries, country):
    if country in countries:
        return countries.index(country)
    else:
        return "Not Found in List"

countries = ["Nepal", "India", "Australia", "Thailand", "Germany"]

print(search_country(countries, "JAustralia"))
print(search_country(countries, "Nepal"))