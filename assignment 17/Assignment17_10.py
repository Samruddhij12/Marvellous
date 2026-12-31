def digitSum(no):
    sum = 0 
    for i in no:
        sum = sum + int(i)
    print("The Sum of Digits is: ", sum)

def main():
    no = input("Enter a number: ")
    digitSum(no)

if __name__ == "__main__":
    main()