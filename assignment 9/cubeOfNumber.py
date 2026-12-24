def cubeOfNumber(num):
    return num * num * num

def main():
    print("Cube of a number")
    no = int(input("Enter a number: "))
    ans = cubeOfNumber(no)
    print("The Cube of the number is: ", ans)

if __name__ == "__main__":
    main()