def search(num, numList):
    freq = 0
    for i in numList:
        if i == num:
            freq = freq +1
    print(f"The frequency of {num} is: {freq}")

def main():
    no = int(input("Enter number of elements in the list: "))
    numList = list()
    print("Enter elements")
    for i in range(no):
        a = int(input())
        numList.append(a)

    print("Input Elements are: ")
    for i in numList:
        print(i, end=" ")
    print('\n')

    no2 = int(input("Enter the number to search frequencies from the list: "))
    search(no2, numList)

if __name__ == "__main__":
    main()