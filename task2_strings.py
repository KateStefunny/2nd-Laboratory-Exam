# Task 2: Strings (15 points)
#
# The first five lines read the input for you. Do not change them.
# Then print exactly four lines. Example, if the input is:
#     "  juan "      (first name)
#     " CRUZ"        (last name)
#     " rice meal "  (item)
#     2              (quantity)
#     2024-1234      (student ID)
# the program prints:
#     Customer: Juan Cruz
#     Initials: J.C.
#     Item: Rice Meal x2
#     ID: ******234
#
# Hints: strip(), title(), upper(), indexing like name[0], slicing like text[-3:],
#        len(), "*" * 5, and f-strings.
#
# RULE: never put text inside input(). The grader types the answers for you.

first_name = input()
last_name = input()
item = input()
qty = input()
student_id = input()

price = float(price_text.replace("P", "").replace(",", ""))
subtotal = price * qty

if customer_type == "student":
    discount = subtotal * 0.10
elif customer_type == "senior" or customer_type == "pwd":
    discount = subtotal * 0.20
else:
    discount = 0

if subtotal >= 500:
    discount = discount + 25

discount = round(discount, 2)
vat = round((subtotal - discount) * 0.12, 2)
total = round((subtotal - discount) + vat, 2)
