
# Create a list of numbers and print the even and odd numbers using a loop.
numbers = [20, 3, 4, 11, 31, 14, 16]

print("Even numbers:")

for num in numbers:
    
    if num % 2 == 0:
        print(num)

print("Odd numbers:")

for num in numbers:
    
    if num % 2 != 0:
        print(num)