e# Task 2: Strings (15 points)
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

# TODO: write your code below
first_clean = first_name.strip().title()
last_clean = last_name.strip().title()
item_clean = item.strip().title()
qty_clean = qty.strip()
id_clean = student_id.strip()

first_initial = first_clean[0].upper()
last_initial = last_clean[0].upper()

masked_len = max(0, len(id_clean) - 3)
masked_id = ("*" * masked_len) + id_clean[-3:]

print(f"Customer: {first_clean} {last_clean}")
print(f"Initials: {first_initial}.{last_initial}.")
print(f"Item: {item_clean} x{qty_clean}")
print(f"ID: {masked_id}")
