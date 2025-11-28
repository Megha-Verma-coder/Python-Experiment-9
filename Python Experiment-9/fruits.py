# fruits.py

# Original list of fruits
fruits = ["apple", "banana", "mango", "orange", "grapes"]

# 1. Find length of the list
print("Length of the list:", len(fruits))

# 2. Check if a fruit exists in the list
fruit_to_check = "mango"
if fruit_to_check in fruits:
    print(f"{fruit_to_check} exists in the list.")
else:
    print(f"{fruit_to_check} does not exist in the list.")

# 3. Create a copy of the list
fruits_copy = fruits.copy()
print("Copied list:", fruits_copy)