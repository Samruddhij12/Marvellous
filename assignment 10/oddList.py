def OddList(num):
    result = list()
    for i in range(1, num+1):
        if (i%2 != 0):
            result.append(i)
    return result

def main():
    print("Check Odd numbers till n")
    no = int(input("Enter the number: "))
    ans = OddList(no)
    print("The Odd numbers till ", no, "are: ", ans)


if __name__ == "__main__":
    main()