def multiplicationTable(num):
    result = list()
    for i in range(1,11):
        result.append(num * i)
    return result

def main():
    print("Multiplication Table")
    no = int(input("Enter a number: "))
    ans = multiplicationTable(no)
    print("The multiplication table of the number is: ", ans)


if __name__ == "__main__":
    main()