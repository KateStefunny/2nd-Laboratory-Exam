# Task 1: Bug hunt (10 points)
#
# The canteen stamp card gives a tier based on points:
#     500 points or more  -> Gold
#     100 to 499 points   -> Silver
#     0 to 99 points      -> Bronze
#
# The program below was written by a tired classmate and it prints the wrong tier
# for some inputs. Run the tests, find the bug, and fix it.
#
# Your commit message must say what the bug was (example: "Fix tier bug: ...").


#added try - except for input validation
try:
    #added a place holder inside the input()
    points = int(input("Enter points: "))

    #added points <= 499 for silver identification ana "and" keyword
    if points >= 100 and points <= 499:
        print("Silver")
    elif points >= 500:
        print("Gold")
    elif points >= 0 and points <= 99: #changed else into elif for 0-99 points
        print("Bronze")
    else:
        print("Invalid Points. Enter only positive numbers/points.") #Invalid for negatives
except ValueError:
    print("Invalid Input! Enter numbers only.")
