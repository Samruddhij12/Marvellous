isDivisible = lambda no : True if (no%5 ==0) else False

def main():
    print("Divisible by 5")
    num = int(input("Enter the number: "))
    print(f"Is the {num} divisible by 5: {isDivisible(num)}")

if __name__ == "__main__":
    main()