def pattern(no):
    for i in range(no):
        print("*", end=" ")

def main():
    no = int(input("Enter number of stars: "))
    pattern(no)

if __name__ == "__main__":
    main()