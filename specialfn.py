def sum_even(n):
    is_even = lambda x: x % 2 == 0
    # base condition
    if n <= 0:
        return 0
    if is_even(n):
        return n + sum_even(n - 1)
    else:
        return sum_even(n - 1)
n = int(input("Enter a number: "))
result = sum_even(n)
print("sum of all number:", result)


import re

# Validate age (1 to 120)
def validate_age(age):
    return bool(re.fullmatch(r"(?:[1-9]|[1-9]\d|1[01]\d|120)", age))


# Validate phone number (10 digits)
def validate_phone(phone):
    return bool(re.fullmatch(r"[6-9]\d{9}", phone))


# Validate date (DD-MM-YYYY)
def validate_date(date):
    return bool(re.fullmatch(
        r"(0[1-9]|[12]\d|3[01])-(0[1-9]|1[0-2])-\d{4}",
        date
    ))

#extract 
import re

def extract_hashtags(text):
    return re.findall(r"#\w+", text)

# testing
print("== Age Validation ==")
for age in ["25", "0", "150", "abc", "120"]:

    print(f"{age}: {validate_age(age)}")
    print(f"{age:>5} -> {validate_age(age)}")

print("\n== Phone Number Validation ==")
for phone in ["9876543210", "1234567890", "987654321"]:

    print(f"{phone:>12}: {validate_phone(phone)}")
print("\n== Date Validation ==")
for date in ["01-01-2020", "31-12-2020", "32-01-2020"]:

    print(f"{date:12}: {validate_date(date)}")

print("\n""== Hashtag Extraction ==")

descriptions = "Join our #techfest2027 this weekend! learn python and # web development. #coding #programming"
print("DESCRIPTION:", descriptions)
print("Hashtags:", extract_hashtags(descriptions))
