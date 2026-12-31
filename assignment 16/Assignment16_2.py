def ChkEven(no):
    if no%2 == 0:
        print('Even Number')
    else:
        print('Odd NUmber')

def main():
    no = int(input("Enter a number: "))
    ChkEven(no)

if __name__ == "__main__":
    main()