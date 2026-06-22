# List Comprehensions
Sometimes it can be useful to create a list based on an existing list. We already explored a way of doing this with slices, but slices come with an important limitation - they are only useful to us if all the values we need are next to each other in the list, or are a fixed distance apart. 

For example, if we have a list of 10 unsorted test results we could use slices to get the first five test scores in the list or every second test score. However, we could not easily use slices to quickly get all test scores less than 50. We might instead try and do something like the following:

```py
test_scores = [70, 31, 42, 89, 93, 13, 99, 57, 63, 49]
low_scores = []

for score in test_scores:
    if score < 50:
        low_scores.append(score)

print(low_scores)
# Prints [31, 42, 13, 49]
```

List comprehensions give us a way of doing this all in one line.
```py
test_scores = [70, 31, 42, 89, 93, 13, 99, 57, 63, 49]
low_scores = [score for score in test_scores if score < 50]
print(low_scores)
# Prints [31, 42, 13, 49]
```

As you can see, the list comprehension used to create the ``low_scores`` list is very similar to the for loop with if statement we used in the first example.

The simplest example of a list comprehension is:
```py
numbers = [x for x in range(5)] # Gives [0, 1, 2, 3, 4]
```
There must be:
1. an expression for the value to be inserted into the list (the first x)
2. a ``for`` clause that determines where the values used in the expression come from (in this instance ``x in range(5)``). 
However the syntax allows for additional ``for`` clauses to be added or the use of conditionals with ``if``, as we used in the initial example.

The following are all valid list comprehensions.

```py
no_greetings = [word for word in ["hello", "there", "general", "kenobi"] if word != "hello"] # Gives ["there", "general", "kenobi"]
plus_two = [x + 2 for x in range(4)] # Gives [2, 3, 4, 5]
tuples = [(x, y) for x in [3, 1] for y in [2, 4] if y - x >= 0] # Gives [(3, 4), (1, 2), (1, 4)]
```

## Assignment
Our players are now requesting the ability to filter items in their inventory by key word.

Using a list comprehension, let's write a function that takes a list and a key word as input and returns a new list with all the items containing the key word in their name.

For example:
```py
inventory = ["steel greatsword", "iron sword", "golden bow", "silver axe", "iron hammer"]
filter_inventory(inventory, "sword") # returns ["steel greatsword", "iron sword"] 
filter_inventory(inventory, "bow") # returns ["golden bow"]
filter_inventory(inventory, "iron") # returns ["iron sword", "iron hammer"]
```

## Tip
We can use the ``in`` keyword with strings to check if one string appears exactly in another.

For example:
```py
print("book" in "bookshelf") # True
print("Book" in "bookshelf") # False - capitals matter!
```
