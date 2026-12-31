def factors(no):
    ans = 0
    factors = []
    
    for i in range(1,no):
        if no%i == 0:
            factors.append(i)

    for j in factors:
        ans = ans + j

    return ans

def main():
    no = int(input("Enter a number: "))
    result = factors(no)
    print(f"THe Addition of {no} factors is: {result}")

if __name__ == "__main__":
    main()