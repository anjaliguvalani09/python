import re

pattern = r"Hello"
text = "Hello world!"
match = re.search(pattern, text)
print(f"found : {bool(match)}")  # Output: found : True
