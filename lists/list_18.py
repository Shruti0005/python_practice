# Find the sum of all even numbers in a list.
numbers = [8, 7, 9, 1, 2, 3, 4]

total_even_num = 0
total_odd_num = 0

for num in numbers:
    if num % 2 == 0:
        total_even_num += num
    
    else:
        total_odd_num += num

print(f"Sum of even numbers: {total_even_num}")
print(f"Sum of odd numbers: {total_odd_num}")
