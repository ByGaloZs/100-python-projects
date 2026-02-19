"""
Task03:
    1) Create a greeting for your program.
    2) Ask the user for the name of the person they want to greet and store it in a variable.
    3) Ask the user for the name of a pet and store it in a variable.
    4) Combine the nameof their city and pet's name and show them their band name.
"""

print("Welcome to the Band Name Generator!")
city_name = input("What's the name of the city you grew up in?\n")
pet_name = input("What's your pet's name?\n")
band_name = city_name + " " + pet_name
print("Your band name could be " + band_name)
