# (2) Creating your own package.
# Create a package (folder) called utils with an empty __init__.py.
#
# Inside utils create two python files called math_utils.py and string_utils.py.
#
#           math_utils.py
#  functions to perform operations such as addition, subtraction,
# multiplication, division and getting remainder with two numbers as inputs.
#
#         string_utils.py.
#  functions to convert lower case to upper case, upper case to lower case and
# to concatenate strings.
#
# In a different program, import math_utils and string_utils to
#
#     use the modules to print the output for the following: a) 34 and 45, b) ’BDBH’ and ’101’.

from utils_package import math_utils, strings_utils

# Mathematical operations using 34 and 45
a = 34
b = 45

print("Mathematical Operations:")
print("Addition:", math_utils.add(a, b))
print("Subtraction:", math_utils.subtract(a, b))
print("Multiplication:", math_utils.multiply(a, b))
print("Division:", math_utils.divide(a, b))
print("Remainder:", math_utils.remainder(a, b))

# String operations using BDBH and 101
str1 = "BDBH"
str2 = "101"

print("\nString Operations:")
print("Uppercase:", strings_utils.to_uppercase(str1))
print("Lowercase:", strings_utils.to_lowercase(str1))
print("Concatenation:", strings_utils.concatenate(str1, str2))