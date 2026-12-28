import functools

product = lambda no1, no2 : int(no1) * int(no2)

def main():
    print("The program gives product of all elements")
    numList = input("Enter the number separated by spaces: ").split()
    rdata = functools.reduce(product, numList)
    print(f"The products of {numList} elements is: {rdata}")

if __name__ == "__main__":
    main()