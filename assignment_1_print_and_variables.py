# ============================================
# ASSIGNMENT 1: PRINT STATEMENTS & VARIABLES
# ============================================
#
# Goal: Get comfortable with print() and with storing QA-style test data
# in variables of different data types (str, int, float, bool).
#
# Instructions:
# - Replace each TODO with your own code.
# - Run the file (python assignment_1_print_and_variables.py)
#   and compare your output with the "Expected" comments.


# ---- PART A: print() ----
# print() shows a value on the screen. Text goes inside quotes.

# TODO: Print the text: Hello, QA world!
#
# Expected:
#   Hello, QA world!


# TODO: Print three numbers on three separate lines: 5, 50, 500
# (numbers do NOT need quotes)


# TODO: Print the result of a calculation, e.g. 12 + 8 and 6 * 4
#
# Expected:
#   20
#   24


# TODO: Print text and numbers together using commas, e.g.
#   I executed 40 test cases today
# Hint: print("I executed", 40, "test cases today")


# ---- PART B: Variables & data types ----
# A variable is a name that stores a value so you can reuse it.

# TODO: Create these four variables with your own values:
#   tester_name        -> a string (text in quotes), e.g. "Anita"
#   test_cases_written -> an integer (whole number)
#   pass_percentage    -> a float (decimal number)
#   is_automated       -> a boolean (True or False, no quotes!)


# TODO: Print all four variables in one print() call.


# ---- PART C: Checking data types ----
# type() tells you what kind of value a variable holds.

# TODO: Print the type of each variable from Part B, e.g.
#   print(type(tester_name))
#
# Expected:
#   <class 'str'>
#   <class 'int'>
#   <class 'float'>
#   <class 'bool'>


# ---- PART D: Updating a variable ----
# Variables can change. A new value replaces the old one.

# TODO: You wrote 5 more test cases. Add 5 to test_cases_written
# and print the new value with a label, e.g.
#   Test cases written: 45


# ---- BONUS ----
# TODO: Build one sentence using an f-string, e.g.
#   Anita wrote 45 test cases with a 92.5% pass rate
# Hint: f"{tester_name} wrote {test_cases_written} test cases ..."
#
# In one line, what is the difference between True and "True"?
#
# Your explanation:
