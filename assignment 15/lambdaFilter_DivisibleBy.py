divisible = lambda no : no if ((int(no)%3 == 0 ) and (int(no)% 5 == 0)) else None

def main():
    print("Numbers divisible by 3 and 5")
    numList = input("Enter numbers separated by spaces: ").split()
    fdata = list(filter(divisible, numList))
    print(f"The numbers divisible by 3 and 5 from {numList} are: {fdata}")

if __name__ == "__main__":
    main()