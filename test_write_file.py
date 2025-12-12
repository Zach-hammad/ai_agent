import os

from functions.write_file import write_file

result1 = write_file("calculator", "lorem.txt", "wait, this isn't lorem ipsum")
result2 = write_file("calculator", "pkg/morelorem.txt", "lorem ipsum dolor sit amet")
result3 = write_file("calculator", "/tmp/temp.txt", "this should not be allowed")


print("Result for main.py")
print(f"  {result1}")

print("Result for calc.py")
print(f"  {result2}")

print("Result for '/tmp' directory:")
print(f"  {result3}")
