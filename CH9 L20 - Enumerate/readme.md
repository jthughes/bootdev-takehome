# Enumerate
It is really nice that Python allows us to easily loop through every value of a list, but sometimes we want to make use of knowing how far through the list we are, or how many times we have run the loop.

One way we could do this is with a counter variable:
```py
numbers = [13, 17, 31, 19]
count = 0
for x in numbers:
    print(f"{count}. {x}")
    count = count + 1
# Prints:
# 0. 13
# 1. 17
# 2. 31
# 3. 19
```
The ``enumerate`` function allows us to do this more concisely. If we give ``enumerate`` a list, it will return an enumerate object which we can loop over to get a tuple containing the position of the value in the list as well as the value:
```py
numbers = [13, 17, 31, 19]
for item in enumerate(numbers):
    print(item)
# Prints:
# (0, 13)
# (1, 17)
# (2, 31)
# (3, 19)
```

## Starting count
By default, the ``enumerate`` function will start counting from zero, but we can optionally provide ``enumerate`` a starting value to use:
```py
favourite_things = ["Apple Crumble", "Chocolate Pudding", "Pavlova"]
for item in enumerate(favourite_things, 1):
    index, thing = item
    print(f"{index}. {thing}")
# Prints:
# 1. Apple Crumble
# 2. Chocolate Pudding
# 3. Pavlova
```
# Enumerate object
It is worth noting that enumerate retuns an 'enumerate object' not a list. While we can directly use it in a for loop, if we want to use it like a list we have to convert it back to a list:
```py
colors = ["red", "blue", "green"]
print(enumerate(colors)) 
# Prints: <enumerate object at 0xf249f0>
print(list(enumerate(colors)))
# Prints: [(0, 'red'), (1, 'blue'), (2, 'green')]
```

## Assignment
The Fantasy Quest leaderboards currently displays the top ten ranked players in order but does not list the leaderboard position next to the usernames. Let's fix that!

**Complete the ``get_leaderboard_rank`` function.** It takes a list of usernames sorted from highest ranked to lowest ranked, and returns a list of tuples. The tuples should contain the leaderboard position of the player (starting from 1) and the player's username. If there are no usernames in the provided list, return ``None`` instead.
