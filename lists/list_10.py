# Count how many times the number 5 appears in a list.

numbers = [2, 4, 5, 7, 3, 5, 10, 3, 5, 9]

target = 5
count_num = 0

for num in numbers:

    if target == num:
        count_num += 1

print(f"In this list 5 number present {count_num} times.")