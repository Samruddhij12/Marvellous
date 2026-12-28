sqaureOfNo = lambda no: int(no) ** 2  #type conversion is necessary

def main():
    noList = input("Enter numbers separated by spaces: ").split()  #original input is string and split() makes list of strings
    mdata = list(map(sqaureOfNo, noList))
    print("The square of numbers are: ", mdata)

if __name__ == "__main__":
    main()