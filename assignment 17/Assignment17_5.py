def prime(no):
    for i in range(2,no):
        if (no%i == 0):
            print("The number is not a Prime Number")
            return
        else:
            print("The number is a Prime Number")
            return

def main():
    no = int(input("Enter a number: "))
    prime(no)
 
if __name__ == "__main__":
    main()