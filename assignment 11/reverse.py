def reverseNumber(num):
    result = ""
    char = ""
    while(num>0):
        char = num/10
        result = result + char
        

def main():
    print("Reverse the number")
    no = int(input("Enter a number: "))
    ans = reverseNumber(no)
    print("The reverse number is: ", ans)

if __name__ == "__main__":
    main()