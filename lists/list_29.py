# Move all zeros to the end of a list.

numbers = [3, 0, 4, 5, 8, 0, 1, 2, 0, 11]

count_num = 0
new_list = []

for n in numbers:

    if n == 0:
        count_num += 1
        continue    

    new_list.append(n)    

for c in range(count_num):
    new_list.append(0)
    
print(new_list)