def sumOfNumbers(num):
    sum = 0
    for i in range(1, num + 1):
        sum = sum + i
    return sum

def main():
    print("Sum of numbers from 1 to n")
    no = int(input("Enter a number: "))
    ans = sumOfNumbers(no)
    print("The sum of numbers from 1 to", no, "is:", ans)

if __name__ == "__main__":
    main()