# ---- PART A: Arithmetic operators ----
total_tests = 50
passed_tests = 43
failed_tests = total_tests - passed_tests 
print("Failed test cases:", failed_tests)
pass_percentage = (passed_tests / total_tests * 100)
print("Pass percenatge:", pass_percentage)
tester=3
print("Tests per tester:", (total_tests//tester))
page_title = "Miko Parent App - Login"
print(len(page_title))

# TODO: Print page_title in UPPER case and in lower case.
print(page_title.upper())
print(page_title.lower())

#Print the first character and the last character of page_title.
print("First character:" ,page_title[0])
print("Last character:" ,page_title[-1])
# TODO: Print only the word "Login" using slicing.
print(page_title[-8:])

raw_username = "   Anita.Hande@Example.com   "
clean_username = raw_username.strip().lower()
print(clean_username)

#TODO: Use .replace() to change "Login" to "Signup" in page_title
new_title=page_title.replace("Login", "Signup")
print("New title:", new_title)

# TODO: Use the "in" keyword to check whether "@" is in clean_username.
print("@" in clean_username)

# ---- PART D: Comparison operators (actual vs expected) ----
expected_title = "Miko Parent App - Login"
actual_title = "Miko Parent App - login"
print(actual_title==expected_title)
print(actual_title.lower() == expected_title.lower())

# TODO: Print whether response_time_ms is within the limit (<=).

response_time_ms = 850
max_allowed_ms = 1000
print(response_time_ms<=max_allowed_ms)

total_tests = 50
passed_tests = 43

percentage = (passed_tests / total_tests) * 100

print(f"{passed_tests} of {total_tests} tests passed ({percentage:.1f}%)")

