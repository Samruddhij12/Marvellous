multiplication = lambda no1, no2 : no1 + no2

def main():
    print("multiplication of two numbers")
    num1 = int(input("Enter the first number: "))
    num2 = int(input("Enter the second number: "))
    print(f"The Multiplication of {num1} and {num2} is: {multiplication(num1, num2)}")

if __name__ == "__main__":
    main()