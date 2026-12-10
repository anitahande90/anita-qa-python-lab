# ============================================
# ASSIGNMENT 2: STRINGS & OPERATORS
# ============================================
#
# Goal: Work with text (strings) the way a tester does - cleaning up
# values, comparing actual vs expected, and doing quick math on test
# results with arithmetic and comparison operators.
#
# Instructions:
# - Replace each TODO with your own code.
# - Run the file (python assignment_2_strings_and_operators.py)
#   and compare your output with the "Expected" comments.


# ---- PART A: Arithmetic operators ----
# +  -  *  /  //  %  **

total_tests = 50
passed_tests = 43

# TODO: Create failed_tests = total_tests - passed_tests and print it
# with a label.
#
# Expected:
#   Failed tests: 7


# TODO: Calculate the pass percentage (passed / total * 100)
# and print it.
#
# Expected:
#   Pass percentage: 86.0


# TODO: 50 tests are split across 3 testers.
# Use // to print how many tests each tester gets,
# and % to print how many are left over.
#
# Expected:
#   Tests per tester: 16
#   Leftover tests: 2


# ---- PART B: String basics ----

page_title = "Miko Parent App - Login"

# TODO: Print the length of page_title using len().
#
# Expected:
#   23


# TODO: Print page_title in UPPER case and in lower case.
#
# Expected:
#   MIKO PARENT APP - LOGIN
#   miko parent app - login


# TODO: Print the first character and the last character of page_title.
# Hint: page_title[0] and page_title[-1]
#
# Expected:
#   M
#   n


# TODO: Print only the word "Login" using slicing.
# Hint: page_title[-5:]
#
# Expected:
#   Login


# ---- PART C: Cleaning test data ----
# Data copied from a form or a log often has extra spaces or odd casing.

raw_username = "   Anita.Hande@Example.com   "

# TODO: Remove the extra spaces with .strip(), make it lower case
# with .lower(), and store the result in clean_username. Print it.
#
# Expected:
#   anita.hande@example.com


# TODO: Use .replace() to change "Login" to "Signup" in page_title
# and print the result.
#
# Expected:
#   Miko Parent App - Signup


# TODO: Use the "in" keyword to check whether "@" is in clean_username.
# Print the result.
#
# Expected:
#   True


# ---- PART D: Comparison operators (actual vs expected) ----
# ==  !=  >  <  >=  <=   -> each one gives True or False

expected_title = "Miko Parent App - Login"
actual_title = "Miko Parent App - login"

# TODO: Print whether actual_title == expected_title.
#
# Expected:
#   False


# TODO: Compare them again, but ignore upper/lower case.
# Hint: use .lower() on both sides.
#
# Expected:
#   True


response_time_ms = 850
max_allowed_ms = 1000

# TODO: Print whether response_time_ms is within the limit (<=).
#
# Expected:
#   True


# ---- BONUS ----
# TODO: Use an f-string to print a one-line summary like this,
# using the variables from Part A:
#   43 of 50 tests passed (86.0%)
#
# In one line, what is the difference between = and == ?
#
# Your explanation:
