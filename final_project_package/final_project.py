def read_file():
    filename = input("Enter the filename: ")
    try:
        with open(filename, "r") as f:
            print(f.read())
    except FileNotFoundError:
        print("File not found.")

def copy_file():
    source = input("Enter source file name: ")
    destination = input("Enter destination filename: ")
    try:
        with open(source, "r") as f:
            contents = f.read()
        with open(destination, "w") as f:
            f.write(contents)
        print("File copied successfully.")
    except FileNotFoundError:
        print("Source file not found.")

def write_to_file():
    filename = input("Enter filename: ")
    text = input("Enter text to write: ")
    with open(filename, "w") as f:
        f.write(text)
    print("Text written successfully.")

def compare_strings():
    str1 = input("Enter first string: ")
    str2 = input("Enter second string: ")
    if str1 == str2:
        print("The strings are the same")
    else:
        print("The strings are different.")

def search_in_file():
    filename = input("Enter filename: ")
    word = input("Enter word to search: ")
    try:
        with open(filename, "r") as f:
            for line in f:
                if word in line:
                    print(line.strip())
    except FileNotFoundError:
        print("File not found.")

def compare_numbers():
    num1 = float(input("Enter first number: "))
    num2 = float(input("Enter second number: "))
    if num1 == num2:
        print("Numbers are equal.")
    elif num1 > num2:
        print(f"{num1} is greater than {num2}")
    else:
        print(f"{num1} is less than {num2}")


def menu():
    while True:
        print("\n--- Multi-Purpose Script Menu ---")
        print("1. Read from a file and display contents")
        print("2. Copy file contents into another file")
        print("3. Write terminal input into a file")
        print("4. Compare two strings")
        print("5. Search for word in file")
        print("6. Compare two numbers")
        print("7. Exit")

        choice = input("Enter choice (1-7): ")

        if choice == "1":
            read_file()
        elif choice == "2":
            copy_file()
        elif choice == "3":
            write_to_file()
        elif choice == "4":
            compare_strings()
        elif choice == "5":
            search_in_file()
        elif choice == "6":
            compare_numbers()
        elif choice == "7":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")
            
if __name__ == "__main__":
    menu()
