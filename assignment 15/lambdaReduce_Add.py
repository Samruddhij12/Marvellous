import functools

addition = lambda no1, no2: int(no1) + int(no2)  #type conversion is necessary

def main():
    print("Addition of the given list")
    numList = input("Enter numbers separated by spaces: ").split()
    rdata = functools.reduce(addition, numList)
    print(f"The addition of given {numList} is: {rdata}")


if __name__ == "__main__":
    main()