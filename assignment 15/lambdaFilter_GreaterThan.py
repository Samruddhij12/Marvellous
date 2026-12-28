greater = lambda no : no if (int(no) > 5) else None 

def main():
    print("NUmbers greater than 5")
    numList = input("Enter numbers separated by spaces: ").split()
    fdata = list(filter(greater, numList))
    print(f"The numbers from {numList} greater than 5 are: {fdata}")

if __name__ == "__main__":
    main()