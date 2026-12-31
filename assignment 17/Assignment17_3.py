def factorial(no):
    ans = 1
    for i in range(1,no+1):
        ans = ans * i
    return ans

def main():
    no = int(input("Enter a number: "))
    result = factorial(no)
    print(f"THe Factorial of {no} is: {result}")

if __name__ == "__main__":
    main()