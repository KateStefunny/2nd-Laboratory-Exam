# Task 4: Conditions (25 points)
#
# Discount rules for the canteen:
#     student            -> 10% off the subtotal
#     senior or pwd      -> 20% off the subtotal
#     any other customer -> no percentage discount
# Extra rule: if the subtotal is 500 or more, take an additional 25 pesos off.
# Both rules can apply together (for example a student with a 600 peso order).
#
# The customer type may be typed in any capitalisation and with extra spaces,
# so " SENIOR " counts as senior.
#
# The first three lines read the input for you. Do not change them.
# Print exactly three lines. Example, if the input is student, 200 and 300:
#     Discount: 20.00
#     Payable: 180.00
#     Payment OK
#
# Rules:
#   Discount = percentage discount + the extra 25 if it applies, rounded to 2 decimals
#   Payable  = subtotal - discount, rounded to 2 decimals
#   Last line is "Payment OK" if the payment covers the payable amount
#   (paying the exact amount is OK), otherwise "Insufficient payment".
#
# RULE: never put text inside input(). The grader types the answers for you.

customer_type = input()
subtotal = float(input())
payment = float(input())

# TODO: write your code 

discount = 0

if customer_type.lower() == "seinor" or customer_type.lower() == "pwd" :
    discount = subtotal * 0.20
elif customer_type.lower() == "student" :
    discount = subtotal * 0.10

if subtotal >= 500 :
    discount += 25

discount = round(discount,2)

payable = subtotal - discount
payable = round(payable,2)

if payment >= payable :
    status = "payment ok"
else :
    status = "inufficient payment"


print(f"\ndiscount : {discount:.2f}\n"
      f"payable : {payable:.2f}")
print(status)


