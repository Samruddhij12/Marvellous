even = lambda no : True if (no%2 ==0) else False

def main():
    print("Enter the number to check whether it is even or not")
    num = int(input("Enter the number: "))
    print(f"Is the {num} even: {even(num)}")

if __name__ == "__main__":
    main()