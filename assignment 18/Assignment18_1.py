def digitSum(no):
    sum = 0 
    for i in no:
        sum = sum + int(i)
    print("The Sum of Digits is: ", sum)

def main():
    no = int(input("Enter number of elemnts in the list: "))
    numList = list() 
    print("Enter numbers")
    for i in range(no):
        a = int(input())
        numList.append(a)
    digitSum(numList)

if __name__ == "__main__":
    main()