from functions.get_files_info import get_files_info
if __name__ == "__main__":
    print("Result for current directory:")
    result = get_files_info("calculator", ".")
    print(result)

    print("Result for 'pkg' directory:")
    result = get_files_info("calculator", "pkg")
    print(result)

    print("Result for '/bin' directory:")
    result = get_files_info("calculator", "/bin")
    print(result)

    print("Result for '../' directory:")
    result = get_files_info("calculator", "../")
    print(result)