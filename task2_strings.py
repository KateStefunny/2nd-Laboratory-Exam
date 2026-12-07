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


# TODO: write your code below

try: # used try - except for input validation & inputs have .strip() to handle white spaces
    first_name = input().strip()
    last_name = input().strip()
    item = input().strip()
    qty = int(input())
    student_id = int(input())
except ValueError as err:
    print(f"Invalid Input! Enter correct data type value or Input must not be empty.")
else:
    if first_name == "" or last_name == "" or item == "" or qty == 0 or student_id == "": # checks if each input has a value
        print("Each input must not be empty. Run the file again")
    elif qty < 0: # no negative quantities
        print("Invalid Input! negative quantity not allowed")
    else: # the output of the result
        print() 
        print(f"Customer: {first_name} {last_name}")
        print(f"Initials: {first_name[0].upper()}. {last_name[0].upper()}.")
        print(f"Item: {item} x{qty}")
        IdtoString = str(student_id)
        print(f"ID: {"*" * 6}{IdtoString[-3:]}")