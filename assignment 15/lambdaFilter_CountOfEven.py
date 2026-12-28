even = lambda no : no if (int(no)%2 ==0) else None

def main():
    print("Count of even numbers from list")
    numList = input("Enter numbers separated by spaces: ").split()
    fdata = list(filter(even, numList))
    fdata = len(fdata)
    print(f"The count of even numbers from {numList} is: {fdata}")

if __name__ == "__main__":
    main()