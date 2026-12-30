# 1. Number logic with user input
user_num = int(input("Enter a number: "))
evens = [n for n in range(1, user_num + 1) if n % 2 == 0]

# 2. Fruit logic
fruits = ["apple", "banana", "cherry", "apricot"]
long_fruits = [f.upper() for f in fruits if len(f) > 5]

print("Evens:", evens)
print("Long fruits:", long_fruits)