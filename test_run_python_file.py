from functions.run_python import run_python_file

if __name__ == "__main__":
    print("Results for main.py")
    result = run_python_file("calculator", "main.py")
    print(result)

    print("Results for main.py and 3 + 5")
    result = run_python_file("calculator", "main.py", ["3 + 5"])
    print(result)

    print("Results for tests.py")
    result = run_python_file("calculator", "tests.py")
    print(result)

    print("Results for ../main.py")
    result = run_python_file("calculator", "../main.py")
    print(result)

    print("Results for nonexistent.py")
    result = run_python_file("calculator", "nonexistent.py")
    print(result)

    print("Results for lorem.txt")
    result = run_python_file("calculator", "lorem.txt")
    print(result)