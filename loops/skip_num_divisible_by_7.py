# Print numbers from 1 to 100, but skip numbers divisible by 5

for i in range(1, 101):
    
    if i % 5 == 0:
        continue
    
    print(i)