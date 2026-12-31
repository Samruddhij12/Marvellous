def pattern(no):
    for i in range(no):
        for j in range(no, i, -1):
            print("*", end=" ")
        print("\n")

def main():
    num = int(input("Enter a number: "))
    pattern(num)

if __name__ == "__main__":
    main()