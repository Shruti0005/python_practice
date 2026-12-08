# Move all zeros to the end of a list.

numbers = [3, 0, 4, 5, 8, 0, 1, 2, 0, 11]

non_zeros = [n for n in numbers if n != 0]
zeros = [n for n in numbers if n == 0]

new_list = non_zeros + zeros

print(new_list)