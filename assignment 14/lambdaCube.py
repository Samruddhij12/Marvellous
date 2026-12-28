cube_no = lambda no: no**3

def main():
    num = int(input("Enter a number: "))
    print(f"The square of {num} is {cube_no(num)}")

if __name__ == "__main__":
    main()