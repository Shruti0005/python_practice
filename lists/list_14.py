# Count the number of even and odd elements in a list.

numbers = [2, 4, 12, 1, 6, 7, 8, 11, 15, 31, 60, 5]

even_count = 0
odd_count = 0

for num in numbers:

    if num % 2 == 0:
        even_count += 1

    else:
        odd_count += 1

print(f"Even numbers count: {even_count}")
print(f"Odd numbers count: {odd_count}")