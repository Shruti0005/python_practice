# Sort a list of numbers in ascending order and descending order.
numbers = [4, 3, 2, 6, 1, 9, 11, 29, 9, 7]

numbers.sort()
print(f"Ascending order: {numbers}")

numbers.sort(reverse=numbers)
print(f"Descending order: {numbers}")