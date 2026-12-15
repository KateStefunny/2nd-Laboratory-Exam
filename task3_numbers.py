# Task 3: Numbers (15 points)
#
# The first three lines read the input for you. Do not change them.
# price_text is typed like P100 or P1,250.50, so you must remove the "P" and any
# commas before converting it to a number.
#
# Print exactly five lines. Example, if the input is P100, 2 and 300:
#     Subtotal: 200.00
#     VAT (12%): 24.00
#     Total: 224.00
#     Paid: 300.00
#     Change: 76 pesos and 0 centavos
#
# Rules:
#   Subtotal = price x quantity, rounded to 2 decimals
#   VAT      = 12% of the subtotal, rounded to 2 decimals
#   Total    = subtotal + VAT, rounded to 2 decimals
#   Change   = payment - total, rounded to 2 decimals. Show it as whole pesos and
#              centavos. Hint: work in centavos first (change x 100), then use // and %.
# Show money with 2 decimals using f"{value:.2f}".
# You may assume the payment is always enough.
#
# RULE: never put text inside input(). The grader types the answers for you.

price_text = input()
qty = int(input())
payment = float(input())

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

# Print exactly five lines. Example, if the input is P100, 2 and 300:
#     Subtotal: 200.00
#     VAT (12%): 24.00
#     Total: 224.00
#     Paid: 300.00
#     Change: 76 pesos and 0 centavos
# price_text is typed like P100 or P1,250.50, so you must remove the "P" and any
# commas before converting it to a number.
#
# Print exactly five lines. Example, if the input is P100, 2 and 300:
#     Subtotal: 200.00
#     VAT (12%): 24.00
#     Total: 224.00
#     Paid: 300.00
#     Change: 76 pesos and 0 centavos
#

