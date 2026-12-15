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
print(f"Customer : {first_name.strip()} {last_name}")
print(f"Initials : {first_name.strip()[0]}.{last_name.strip()[0]}.")
print(f"item : {item.strip()} x{qty}")

price_text = price_text.replace("p", "")
price_text = price_text.replace(",", "")
price_text =float(price_text)

# TODO: write your code below

subtotal = price_text * qty
subtotal = round(subtotal,2)

discount = subtotal * 0.12 
discount = round(discount,2)

sub = subtotal + discount

total = payment - sub
total = round(total,2)

pesos = int(total)

change = round((total - pesos)*100)

print(f"subtotal : {subtotal:.2f}")
print(f"VAT (12%) : {discount:.2f}")
print(f"Total : {sub:.2f}")
print(f"Paid : {payment:.2f}")
print(f"Change :{pesos} pesos and {change} centavos")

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



