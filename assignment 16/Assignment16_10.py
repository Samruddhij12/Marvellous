def printLine():
    for i in range(10,0,-1):
        print(i,"\t", end=" ")

def DisplayLength(name):
    print(f"Length of the string is: {len(name)}")

def main():
    name = input("Enter a string: ")
    DisplayLength(name)

if __name__ == "__main__":
    main()