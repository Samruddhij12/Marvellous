minNo = lambda no1, no2: no1 if no1 < no2 else no2

def main():
    num1 = int(input("Enter first number: "))
    num2 = int(input("Enter second number: "))
    print(f"The minimum number between {num1} and {num2} is: {minNo(num1, num2)}")

if __name__ == "__main__":
    main()