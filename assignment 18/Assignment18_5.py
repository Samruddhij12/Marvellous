import MarvellousNum

def ListPrime(no):
    sum = 0 
    for i in no:
        result = MarvellousNum.ChkPrime(i)
        if result == True:
            sum = sum + i
    return sum

def main():
    elements = int(input("Enter the number of elements: "))
    numList = list()

    print("Enter the elements :")
    for i in range(elements):
        a = int(input('\t'))
        numList.append(a)

    finalAns = ListPrime(numList)
    print(f"The output of sum of prime numbers is: {finalAns}")

if __name__ == "__main__":
    main()
    