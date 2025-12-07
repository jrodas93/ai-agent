from functions.write_file_content import write_file

if __name__ == "__main__":
    print("Result for lorem.txt:")
    result = write_file("calculator", "lorem.txt", "wait, this isn't lorem ipsum")
    print(result)

    print("Result for morelorem.txt:")
    result = write_file("calculator", "pkg/morelorem.txt", "lorem ipsum dolor sit amet")
    print(result)

    print("Result for temp.txt:")
    result = write_file("calculator", "/tmp/temp.txt", "this should not be allowed")
    print(result)