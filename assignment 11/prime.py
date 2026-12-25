def ChkPrime(num):
    if num > 1:
        for i in range(2, num):
            if num%i == 0:
                return False
        else:
            return True
    else:
            return True

def main():
    print("Check Prime Number")
    no = int(input("Enter the number: "))
    ans = ChkPrime(no)
    if ans == True:
        print(no, "is a Prime Number")
    else:
        print(no, "is not a Prime Number")

if __name__ == "__main__":
    main()