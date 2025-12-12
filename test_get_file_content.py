from functions.get_file_content import get_file_content

result1 = get_file_content("calculator", "main.py")
result2 = get_file_content("calculator", "pkg/calculator.py")
result3 = get_file_content("calculator", "/bin/cat")
result4 = get_file_content("calculator", "pkg/does_not_exist.py")
result5 = get_file_content("calculator", "lorem.txt")

print("Result for lorem.txt")
print(f"   {result5}")

print("Result for main.py")
print(f"  {result1}")

print("Result for calc.py")
print(f"  {result2}")

print("Result for '/bin' directory:")
print(f"  {result3}")

print("Result for '../' directory:")
print(f"  {result4}")
