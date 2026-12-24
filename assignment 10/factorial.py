def factorial(num):
    result = 1
    for i in range(1,num+1):
        result = result * i 
    return result 

def main():
    print("Factorial of Number")
    no = int(input("Enter the number: "))
    ans = factorial(no)
    print("The factorial of ", no, "is: ", ans)

if __name__ == "__main__":
    main()