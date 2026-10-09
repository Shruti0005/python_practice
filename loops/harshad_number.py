# Check whether a number is a Harshad/Niven number.
# Example: 18 → 1 + 8 = 9, and 18 % 9 == 0.


number = int(input("Enter number: "))

n = number
total_digit = 0

while n > 0:
    digit = n % 10
    
    total_digit += digit
    
    n //= 10
    
if number % total_digit == 0:
    print("Harshad number")

else:
    print("Not harshad number")