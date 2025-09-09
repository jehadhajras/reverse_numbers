def reverse_number(n):
    reversed_num = 0  # Variable to store the reversed number

    while n > 0:
        last_digit = n % 10  # Extract the last digit
        reversed_num = reversed_num * 10 + last_digit  # Add the digit to the reversed number
        n = n // 10  # Remove the last digit from the original number

    return reversed_num

# Get input from user
num = int(input("Enter a number: "))

# Print the reversed number
print("Reversed number:", reverse_number(num))




# calculate reversed numbers 

# n = input("Enter The number :")

# Reversed_n = n[::-1]

# print(f"Reversed number : {int(Reversed_n)}") # convert back to integer to remove leading zeros 
