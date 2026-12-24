def squareOfNumber(num):
    return num * num

def main():
    print("Square of a number")
    no = int(input("Enter a number: "))
    ans = squareOfNumber(no)
    print("The square of the number is: ", ans)

if __name__ == "__main__":
    main()