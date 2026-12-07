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

points = int(input("Enter number of points:"))
#The bug was ("points = int(input") doesnt have any input so I add "Enter number of points"
if points >= 500:#The bug was(it should be >=500 instead of >=100)
    medal = "Gold"#THe bus was (i replace the print into medal and turn into gold )
elif points >= 100:#This bug was(i replace the 500 into 100)
    medal = "Silver"#This bug was (I replace gold into Silver)
else:
    medal = "Bronze"#Nothing changes

print("Students POints", [points])#I add this so the points will be print with the medal status
print ("Your Medal Tier is: ", [medal])#The bug was (i put this so the status of the medal will ber known)
