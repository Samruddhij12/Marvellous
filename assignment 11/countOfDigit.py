def countOfDigit(num):
    return len(str(num))

def main():
    print("Count of Digits in a number")
    no = int(input("Enter the number: "))
    ans = countOfDigit(no)
    print("The count of digits in the number is: ", ans)

if __name__ == "__main__":
    main()