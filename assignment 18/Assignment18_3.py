def maxNum(no):
    maxNo = 100000
    for i in no:
        maxNo = min(maxNo, int(i))
    print("The Min no from list is: ", maxNo)

def main():
    no = int(input("Enter number of elemnts in the list: "))
    numList = list() 
    print("Enter numbers")
    for i in range(no):
        a = int(input())
        numList.append(a)
    maxNum(numList)

if __name__ == "__main__":
    main()