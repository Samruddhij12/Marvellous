def ChkGreater(num1, num2):
    if num1 > num2:
        return num1
    elif num2 > num1:
        return num2
    else:
        return num1

def main():
    print("Check the greater of two numbers")
    no1 = int(input("Enter the first number: "))
    no2 = int(input("Enter the second number: "))
    ans = ChkGreater(no1, no2)
    print("The greater number is: ", ans)


if __name__ == "__main__":
    main()