def ChkDivisible(num):
    if num%5 == 0 and num%3 == 0:
        return True
    else:
        return False

def main():
    print("Check whether number is divisible by 3 and 5")
    no = int(input("Enter a number: "))
    ans = ChkDivisible(no)
    if ans == True:
        print("The number is divisible by 3 and 5")
    else:
        print("The number is not divisible by 3 and 5")


if __name__ == "__main__":
    main()