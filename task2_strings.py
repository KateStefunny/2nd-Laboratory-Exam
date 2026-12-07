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
initials = input()
student_id = input()

clean_first = first_name.strip().title()
clean_last = last_name.strip().title()
clean_item = item.strip().title()
clean_initials = initials.strip().title()

print("Customer:", first_name)
print("Initials:", initials)
print("Item:", item)
print("ID:", student_id)

# TODO: write your code below
