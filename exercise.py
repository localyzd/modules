# The 'random' module includes the randrange function, which generates a random integer
# from a specified range.

# Import and use the randrange function from the random module. There are two ways
# to do this: import the entire random module, or import randrange from random. Both
# are valid but will require different syntax.

# Write a simple function that uses the randrange function to generate a list of random
# integers, and prints the result.

import random


def randNumbers():
    numbers = []
    c = 0
    while c < 10:
        numbers.append(random.randint(1, 100))
        c += 1
    print(numbers)


randNumbers()
