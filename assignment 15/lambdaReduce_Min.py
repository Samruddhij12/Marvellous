import functools

minNo = lambda no1, no2 : min(int(no1), int(no2))

def main():
    print("Minimum number from the list")
    numList = input("Enter numbers separated by spaces: ").split()
    rdata = functools.reduce(minNo, numList)
    print(f"The minimum number from the {numList} is: {rdata}")

if __name__ == "__main__":
    main()
