# Creating a list of fruits
fruits = ["apple", "banana", "cherry", "date"]

# Printing the list
print(fruits)

# Accessing elements by index
print(fruits[0])  # Output: apple
print(fruits[2])  # Output: cherry

# Modifying an element
fruits[1] = "blueberry"
print(fruits)  # Output: ['apple', 'blueberry', 'cherry', 'date']

# Adding an element to the end
fruits.append("elderberry")
print(fruits)

# Removing an element
fruits.remove("cherry")
print(fruits)