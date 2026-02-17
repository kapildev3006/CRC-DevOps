num_str = input("Enter the number: ")
prime_sum = 0

for digit in num_str:
    if digit in '2357':
        prime_sum += int(digit)

print("The sum of the prime digits is:", prime_sum)