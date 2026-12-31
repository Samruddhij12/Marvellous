import Arithematic

def main():
    no1 = int(input("Enter first number: "))
    no2 = int(input("Enter second number: "))
    ans = Arithematic.add(no1,no2)
    print(f"THe addition of {no1} and {no2} is: {ans}")

    ans = Arithematic.sub(no1,no2)
    print(f"THe substraction of {no1} and {no2} is: {ans}")
    
    ans = Arithematic.add(no1,no2)
    print(f"THe division of {no1} and {no2} is: {ans}")

    ans = Arithematic.division(no1,no2)
    print(f"THe multiplication of {no1} and {no2} is: {ans}")

if __name__ == "__main__":
    main()