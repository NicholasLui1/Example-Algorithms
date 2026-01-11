'''
Random Item Generators
Contains both random number and random list items generators.
Need to import random module
'''

import random

# Random integer generator for an integer between x and y (inclusive).
def randomInt(x, y):
    num = random.randint(x, y)
    return num

# Random integer generator for an integer between x and y (exclusive) stepping by z.
def randomIntStep(x, y, z):
    num = random.randrange(x, y, z)
    return num

# Random float (percentage) generator for a float between 0.0 and 1.0.
def randomPercent():
    num = random.random()
    return num

# Random float generator for a float between a and b.
def randomFloat(a, b):
    num = random.uniform(a, b)
    return num

# Random item generator for a list that will choose a random item from it.
def randomItem(arr):
    item = random.choice(arr)
    return item

# Tests the random functions.
if __name__ == "__main__":
    x = 1
    y = 10
    z = 2
    a = 1.0
    b = 10.0
    arr = ["Sunday", "Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"]
    
    print(f"Random integer between {x} and {y}: \n{randomInt(x, y)}")
    print(f"Random integer between {x} and {y} stepping by {z}: \n{randomIntStep(x, y, z)}")
    print(f"Random percentage between 0.0 and 1.0: \n{randomPercent():.3f}")    # :.3f limits to 3 decimal places.
    print(f"Random float between {a} and {b}: \n{randomFloat(a, b):.3f}")       # :.3f limits to 3 decimal places.
    print(f"Random item (day) from Days of the Week: \n{randomItem(arr)}")