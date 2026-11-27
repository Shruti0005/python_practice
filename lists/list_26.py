# Find the common elements between two lists.

num_1 = [2, 6, 7, 1, 9]
num_2 = [1, 7, 5, 8, 10, 2]
        
new_list = []

for n1 in num_1:

    for n2 in num_2:

        if n1 == n2:
            new_list.append(n1)
            
print(new_list)