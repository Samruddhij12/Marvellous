odd = lambda no : True if (no%2 !=0) else False

def main():
    print("Enter the number to check whether it is odd or not")
    num = int(input("Enter the number: "))
    print(f"Is the {num} odd: {odd(num)}")

if __name__ == "__main__":
    main()