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

# TODO: write your code below
try:
    price_text = input().upper()
    if price_text[0] != "P": # added a "P" validation, if no P then invalid.
        print("Price input must start at 'P' (P100). Try again.")
    else:
        price = int(price_text[1:]) # changed string to int, disregarded the "P" and the rest turns to integer.
        qty = int(input())
        if qty <= 0:
            print("Quantity must not be negative.")
        else:
            payment = float(input())
            if payment <= 0:
                print("Payment must not be negative.")
                
except ValueError:
    print("Input must be in correct data type.")
else:
    #Calculations with ZeroDivisionError
    try:
        subtotal = price * qty
        vat = subtotal * 0.12
        total = subtotal + vat
        change = payment - total

        total_centavos = round(change * 100)
        pesos = total_centavos // 100
        centavos = total_centavos % 100

        print(f"Subtotal: {subtotal}")
        print(f"VAT (12%): {vat}")
        print(f"Total: {total}")
        print(f"Change: {pesos} pesos and {centavos} centavos")
    
    except ZeroDivisionError:
        print("Some calculations cannot be devided to 0.")
