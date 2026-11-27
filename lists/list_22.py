# Separate the even and odd numbers into two different lists.

numbers = [2, 1, 4, 3, 6, 5, 7, 8, 9, 11, 15, 12, 16]

even_numbers = []
odd_numbers = []

for num in numbers:

    if num % 2 == 0:
        even_numbers.append(num)

    else:
        odd_numbers.append(num)
        
print(f"Even numbers list: {even_numbers}")
print(f"Odd numbers list: {odd_numbers}")