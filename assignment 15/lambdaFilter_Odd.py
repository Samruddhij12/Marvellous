odd = lambda no : no if (int(no) % 2 != 0) else None

def main():
    numList = input("Enter numbers separated by spaces: ").split()
    fdata = list(filter(odd, numList))
    print("The Odd numbers from list are: ", fdata)

if __name__ == "__main__":
    main()