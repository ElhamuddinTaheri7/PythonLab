##### Conditional Statement
# If statement is used to execute a block of code only when a specified condition evaluates to True.
# age = 20
# if age >= 18:
#     print("Eligible to vote.")
# Short-hand if is used to write if statements in a single line. It is useful when only one statement needs to be executed.
# age = 19
# if age > 18: print("Eligible to Vote.")
# If Else statement is used to execute one block of code when the condition is True and another block when the condition is False.
# age = 10
# if age <= 12:
#     print("Travel for free.")
# else:
#     print("Pay for ticket.")
# elif statement is used to check multiple conditions in a program. 
# It executes a block of code when its condition evaluates to True after previous conditions evaluate to False.
# age = 25
# if age <= 12:
#     print("Child.")
# elif age <= 19:
#     print("Teenager.")
# elif age <= 35:
#     print("Young adult.")
# else:
#     print("Adult.")
# Nested if-else statement is an if-else statement placed inside 
# another if or else block. It is used to check conditions within another condition.
# age = 70
# is_member = True
# if age >= 60:
#     if is_member:
#         print("30% senior discount!")
#     else:
#         print("20% senior discount.")
# else:
#     print("Not eligible for a senior discount.")
# Conditional Expression (Ternary Operator) is a short way to write an if-else statement in a single line. 
# It is used when choosing between two values based on a condition.
# age = 20
# s = "Adult" if age >= 18 else "Minor"
# print(s)
# Match-Case statement is used to compare a value against multiple patterns and execute the matching block of code. 
# It is similar to the switch-case statement available in other programming languages.
# number = 2
# match number:
#     case 1:
#         print("One")
#     case 2 | 3:
#         print("Two or Three")
#     case _:
#         print("Other number")