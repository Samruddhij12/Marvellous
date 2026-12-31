def ChkDivisible(no):
    if no%5 == 0:
        print('True')
    else:
        print('False')

def main():
    no = int(input("Enter a number: "))
    ChkDivisible(no)

if __name__ == "__main__":
    main()