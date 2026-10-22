# Create a list of numbers and count how many are even and how many are odd.
numbers = [10, 20, 41, 32, 67, 19, 6, 7, 11, 91]

count_even = 0
count_odd = 0

for num in numbers:

    if num % 2 == 0:
        count_even += 1

    else:
        count_odd += 1

print(f"Even number: {count_even}")
print(f"Odd number: {count_odd}")