number = input("Enter a 4-digit number: ")
if len(number) == 4 and number.isdigit():
    digit_sum = sum(int(digit) for digit in number)
    print("Sum of digits:", digit_sum)
else:
    print("Invalid input. Enter a 4-digit number.")
