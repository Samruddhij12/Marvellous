import functools

maxNo = lambda no1, no2 : max(int(no1) , int(no2))

def main():
    print("Maximum number from the list")
    numList = input("Enter numbers separated by spaces: ").split()
    rdata = functools.reduce(maxNo, numList)
    print(f"The maximum number from {numList} is: {rdata}")

if __name__ == "__main__":
    main()