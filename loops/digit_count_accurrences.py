# Count how many times a particular digit occurs in a number.
# Example: 1223452, digit 2 → 3

number = int(input("Enter number: "))
target = int(input("Enter digit to search: "))
count_digit = 0

while number > 0:
    digit = number % 10
    
    if digit == target:
        count_digit += 1
        
    number //= 10
    
print(count_digit)