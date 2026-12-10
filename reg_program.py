import re

from scope import text
pattern = r"[a-z]\d+"
text = "a123"
match = re.search(pattern, text)
print(bool(match))  # Output: found : True
text2 = "x1 y22 war 234 z333"
match2 = re.search(pattern, text2)
print(matches)




