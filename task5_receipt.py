# Task 5: Put it all together (15 points)
#
# Combine your work from tasks 2, 3 and 4 into one receipt program. Copy and paste
# the parts you need from your own earlier files.
#
# The first seven lines read the input for you. Do not change them.
# Example, if the input is "  juan ", " CRUZ", burger, P100, 2, student and 300,
# the program must print EXACTLY these lines:
#
#     Customer: Juan Cruz
#     Item: Burger x2
#     Subtotal: 200.00
#     Discount: 20.00
#     VAT (12%): 21.60
#     Total: 201.60
#     Paid: 300.00
#     Change: 98 pesos and 40 centavos
#
# Notes:
#   Subtotal and discount work as in tasks 3 and 4.
#   VAT is 12% of the amount AFTER the discount.
#   Total = (subtotal - discount) + VAT, all rounded to 2 decimals.
#   If the payment is not enough, the last two lines are replaced by one line:
#       Insufficient payment
#
# RULE: never put text inside input(). The grader types the answers for you.

first_name = input()
last_name = input()
item = input()
price_text = input()
qty = int(input())
customer_type = input()
payment = float(input())

# TODO: write your code below

#1
clean_first = first_name.strip().title()
clean_last = last_name.strip().title()
clean_item = item.strip().title()
clean_qty = qty.strip()
clean_id = student_id.strip()

masked_id = "*" * (len(clean_id) - 3) + clean_id[-3:]

print(f"Customer: {clean_first} {clean_last}")
print(f"Initials: {clean_first[0]}.{clean_last[0]}.")
print(f"Item: {clean_item} x{clean_qty}")
print(f"ID: {masked_id}")

#4

clean_type = customer_type.strip().lower()

if clean_type == "student":
    discount = subtotal * 0.10
elif clean_type == "senior" or clean_type == "pwd":
        discount = subtotal * 0.20
else:
    discount = 0.0

if subtotal >= 500:
    discount += 25.0

discount = round(discount, 2)
payable = round(subtotal - discount, 2)

print(f"Discount: {discount:.2f}")
print(f"Payable: {payable:.2f}")

if payment >= payable:
    print("Payment OK")
else:
    print("Insufficient payment")
