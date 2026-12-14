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

first_name = input("first name : ")
last_name = input("Last name : ")
item = input("item : ")
price_text = input("enter price : ")
qty = int(input("qty : "))
customer_type = input("type cus : ")
payment = float(input("payment : "))

# TODO: write your code below

# TODO: write your code below
print(f"Customer : {first_name}{last_name}")
print("Initials :",first_name[0] + "." + last_name[0] + ".")
print(f"Item : {item}"  + f" x{qty}")

price1 = price_text.replace("P", "")
price2 = price1.replace(",", "")    

price = float(price2)   

# Step 4: Calculate subtotal
subtotal = price * qty
subtotal = round(subtotal, 2)

# Step 5: Calculate VAT
vat = subtotal * 0.12
vat = round(vat, 2)

# Step 6: Calculate total
total = subtotal + vat
total = round(total, 2)

# Step 7: Calculate change
change = payment - total
change = round(change, 2)

# Step 8: Convert change into centavos
change_centavos = round(change * 100)

pesos = change_centavos // 100
centavos = change_centavos % 100

# Step 9: Display output
print(f"Subtotal: {subtotal:.2f}")
print(f"VAT (12%): {vat:.2f}")
print(f"Total: {total:.2f}")
print(f"Paid: {payment:.2f}")
print(f"Change: {pesos} pesos and {centavos} centavos")

if customer_type.lower() == "student" : 
    discount = subtotal * 0.10
elif customer_type.lower() == "senior" or customer_type.lower() == "pwd"  :
    discount = subtotal * 0.10
else :
    discount = 0
if subtotal >= 500 :
    discount += 0.25

discount = round(discount,2)
payable = round(subtotal - discount,2)

print(f"discount :{discount:.2f}")
print(f"payable :{payable:.2f}")

if payment >= payable :
    print("Payment ok")
else :
    print("Innuficient payment")


