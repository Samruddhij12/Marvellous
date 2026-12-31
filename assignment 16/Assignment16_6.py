def ChkPositive(no):
    if no< 0:
        print('Negative Number')
    elif no > 0:
        print('Positive Number')
    else:
        print("Zero")

def main():
    no = int(input("Enter a number: "))
    ChkPositive(no)

if __name__ == "__main__":
    main()