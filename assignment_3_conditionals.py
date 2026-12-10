# ============================================
# ASSIGNMENT 3: CONDITIONALS (if / elif / else)
# ============================================
#
# Goal: Make decisions in code the way a test does: compare an actual
# result with an expected one and report PASS or FAIL.
#
# Instructions:
# - Replace each TODO with your own code.
# - Run the file (python assignment_3_conditionals.py)
#   and compare your output with the "Expected" comments.
# - Indentation matters! Code inside an if block is indented 4 spaces.


# ---- PART A: if / else ----

expected_status_code = 200
actual_status_code = 200

# TODO: If actual_status_code equals expected_status_code, print
# "PASS", otherwise print "FAIL".
#
# Expected:
#   PASS


expected_button_text = "Submit"
actual_button_text = "Sumbit"

# TODO: Do the same check for the button text, but print a helpful
# message on failure that shows both values.
#
# Expected:
#   FAIL: expected 'Submit' but got 'Sumbit'


# ---- PART B: if / elif / else ----

pass_percentage = 86.0

# TODO: Print a build verdict based on pass_percentage:
#   100            -> "Release: all tests passed"
#   90 or higher   -> "Release with known issues"
#   75 or higher   -> "Hold: needs review"
#   below 75       -> "Blocked: do not release"
#
# Expected (for 86.0):
#   Hold: needs review
#
# Try changing pass_percentage to 100, 95 and 40 and re-run
# to check every branch works.


# ---- PART C: Combining conditions (and / or / not) ----

is_logged_in = True
has_premium = False
age = 8

# TODO: The "Premium Games" screen should only open if the user is
# logged in AND has premium. Print "Open Premium Games" or
# "Show upgrade screen".
#
# Expected:
#   Show upgrade screen


# TODO: The app is for kids aged 5 to 12. Print "Age allowed" if
# age is between 5 and 12 (inclusive), otherwise "Age not allowed".
# Hint: 5 <= age <= 12   or   age >= 5 and age <= 12
#
# Expected:
#   Age allowed


# TODO: Use "not" to print "Please log in" when is_logged_in is False,
# and "Welcome back" otherwise.
#
# Expected:
#   Welcome back


# ---- PART D: Severity of a bug ----

bug_title = "App crashes when opening Settings"

# TODO: Decide the bug's severity from its title:
#   contains "crash"            -> "Critical"
#   contains "slow" or "lag"    -> "Major"
#   anything else               -> "Minor"
# Use .lower() so "Crash" and "crash" both match.
#
# Expected:
#   Severity: Critical


# ---- BONUS ----
# TODO: Write a small login check. Given:
#   username = "anita"
#   password = "Test@123"
# print:
#   "Error: username is required"  if username is empty ("")
#   "Error: password too short"    if password has fewer than 8 characters
#   "Login successful"             otherwise
#
# Expected:
#   Login successful
#
# Then test it yourself with an empty username and with password "abc".
#
# In one line, why does the order of if / elif checks matter?
#
# Your explanation:
