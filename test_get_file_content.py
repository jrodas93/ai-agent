from functions.get_file_content import get_file_content
from config import MAX_CHARS
if __name__ == "__main__":
    print("Result for lorem.txt:")
    result = get_file_content("calculator", "lorem.txt")
    trunc_msg = f'[...File "lorem.txt" truncated at {MAX_CHARS} characters]'

    assert result.endswith(trunc_msg)

    content_part = result[: -len(trunc_msg)]
    assert len(content_part) <= MAX_CHARS

    print("lorem.txt test passed")

    print("Result for main.py:")
    result = get_file_content("calculator", "main.py")
    print(result)

    print("Result for calculator.py:")
    result = get_file_content("calculator", "pkg/calculator.py")
    print(result)

    print("Result for cat:")
    result = get_file_content("calculator", "/bin/cat")
    print(result)

    print("Result for does_not_exist.py:")
    result = get_file_content("calculator", "pkg/does_not_exist.py")
    print(result)