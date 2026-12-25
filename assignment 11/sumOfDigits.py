def sumOfDigits(num):
    sum = 0
    while (num>0):
        rem = num%10
        sum = sum + rem
        num = int(num/10)
    return sum

def main():
    print("Sum of Digits")
    no = int(input("Enter the Number: "))
    ans = sumOfDigits(no)
    print("The sum of Digits, ",no, "is: ", ans)

if __name__ == "__main__":
    main()
