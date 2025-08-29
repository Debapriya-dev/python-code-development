age = 25
if age >= 18:
    print("You are eligible to vote.")
else:
    print("You are not yet eligible to vote.")

# This script checks if a person is eligible to vote based on their age.
# If the age is 18 or older, it prints "You are eligible to vote."
# If the age is less than 18, it prints "You are not yet eligible to vote."
# The variable 'age' is assigned the value 25, which is used in the

discount = 0.2  # 20% discount
price = 50
final_price = price * (1 - discount)
print(final_price)
# eligibility check.
# The variable 'discount' is assigned a value of 0.2, representing a
# 20% discount on the price of an item.
# The variable 'price' is assigned a value of 50, which is the original
# price of the item.


import csv

# Read a CSV file
with open('data.csv', mode='r') as file:
    csv_reader = csv.reader(file)
    for row in csv_reader:
        print(row)  
# This script reads a CSV file named 'data.csv' and prints each row.
# The 'csv' module is used to handle CSV file operations.
# The 'with' statement ensures that the file is properly closed after reading.


original_price = 75
discount_rate = 15

discount = original_price * (discount_rate / 100)
final_price = original_price - discount

print("The final price after discount is: $", final_price)
# This script calculates the final price of an item after applying a discount.
# The variable 'original_price' is assigned a value of 75, which is the
# original price of the item.
# The variable 'discount_rate' is assigned a value of 15, which represents
# the discount amount to be subtracted from the original price.
# The variable 'discount' should be assigned the value of the discount amount.