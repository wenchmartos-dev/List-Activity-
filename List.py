# Basic List Activities

# Activity 1: Create a List
fruits = ["apple", "avocado", "banana"]
print(fruits)

# Activity 2: Access Items
fruits = ["apple", "avocado", "banana"]
print(fruits[0])      # first item
print(fruits[-1])     # last item

# Activity 3: List Length
colors = ["purple", "orange", "blue", "black"]
print(len(colors))


# 2. Modify Lists

# Activity 4: Change Item
fruits = ["apple", "avocado", "banana"]
fruits[1] = "orange"
print(fruits)

# Activity 5: Add Items
fruits = ["apple", "banana"]
fruits.append("mango")
fruits.insert(1, "grape")
print(fruits)

# Activity 6: Remove Items
fruits = ["apple", "avocado", "banana"]
fruits.remove("banana")
fruits.pop()
print(fruits)


# 3. Looping Through Lists

# Activity 7: For Loop
animals = ["dog", "cat", "bird"]
for a in animals:
    print(a)

# Activity 8: With Index
numbers = [10, 20, 30]
for i, n in enumerate(numbers):
    print(f"# {i} : {n}")


# 4. List Operations

# Activity 9: Check if Item Exists
fruits = ["apple", "avocado", "banana"]
print("banana" in fruits)

# Activity 10: Sorting
numbers = [7, 11, 13, 14]
numbers.sort()
print(numbers)
numbers.sort(reverse=True)
print(numbers)

# Activity 11: Copy List
list1 = ["a", "b", "c"]
list2 = list1.copy()
print(list2)
