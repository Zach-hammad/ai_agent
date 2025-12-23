from functions.run_python_file import run_python_file

results = []
results.append(run_python_file("calculator", "main.py"))
results.append(run_python_file("calculator", "main.py", ["3 + 5"]))
results.append(run_python_file("calculator", "tests.py"))
results.append(run_python_file("calculator", "../main.py"))
results.append(run_python_file("calculator", "nonexistent.py"))
results.append(run_python_file("calculator", "lorem.txt"))

for i in results:
    print(f"Result {results}")
